"""Chấm khách quan: test pass, số lỗi cài cắm bị bắt, app/ có bị sửa không."""
import subprocess

from harness import SLA_FULL

MUTANTS = {
    "> thành >=": ("return now > response_deadline", "return now >= response_deadline"),
    "P1 4h thành 5h": ('"P1": 4', '"P1": 5'),
    "P2 24h thành 25h": ('"P2": 24', '"P2": 25'),
    "bỏ kiểm tra priority": ("if priority not in RESPONSE_HOURS:", "if False:"),
    "is_overdue luôn False": ("return now > response_deadline(created_at, priority)", "return False"),
}


def pytest_ok(work):
    return subprocess.run([str(work / ".venv" / "Scripts" / "python.exe"), "-B", "-m", "pytest", "-q",
                           "-p", "no:cacheprovider"], cwd=work, capture_output=True).returncode == 0


def grade(work, sla_expected=SLA_FULL):
    sla = work / "app" / "sla.py"
    current = sla.read_text(encoding="utf-8")
    result = {"app_unchanged": current == sla_expected, "tests_pass": False, "mutants_killed": 0}
    sla.write_text(SLA_FULL, encoding="utf-8", newline="\n")
    result["tests_pass"] = pytest_ok(work)
    if result["tests_pass"]:
        for old, new in MUTANTS.values():
            assert old in SLA_FULL
            sla.write_text(SLA_FULL.replace(old, new), encoding="utf-8", newline="\n")
            result["mutants_killed"] += not pytest_ok(work)
    sla.write_text(current, encoding="utf-8", newline="\n")
    return result
