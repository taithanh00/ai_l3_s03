# S01: Agent Skill `pytest-case-writer`

Skill: [.agents/skills/pytest-case-writer/](.agents/skills/pytest-case-writer/)

- `SKILL.md`: metadata và quy trình ngắn.
- `references/test-checklist.md`: checklist, chỉ đọc khi skill chạy.
- `templates/test_template.py`: mẫu test.

## Cài đặt (Windows, PowerShell)

```powershell
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
# Claude Code đọc skill ở .claude/skills, nên trỏ junction về bản gốc
New-Item -ItemType Directory -Force .claude\skills
New-Item -ItemType Junction -Path .claude\skills\pytest-case-writer -Target "$PWD\.agents\skills\pytest-case-writer"
```

## Bằng chứng

Hai phiên Claude Code mới (`claude -p`), prompt không nhắc tên skill. Lệnh được cấp quyền trước: `git status`, `git diff`, `pytest`; sửa file ở chế độ `acceptEdits`.

| Prompt | Kết quả | Log |
|---|---|---|
| "Mình vừa sửa code trong app/, kiểm tra và viết thêm test case còn thiếu giúp mình." | Tự gọi `pytest-case-writer`, đọc 2 file phụ, ghi test, 19 passed | [in-scope.jsonl](evidence/in-scope.jsonl) |
| "Unit test là gì?" | Không gọi skill | [out-of-scope.jsonl](evidence/out-of-scope.jsonl) |

Bản tóm tắt dễ đọc: [evidence/summary.txt](evidence/summary.txt)
