---
name: pytest-case-writer
description: >-
  Viết, bổ sung và sửa test case pytest cho module Python trong repo này, rồi chạy bộ test thật.
  Dùng khi người dùng yêu cầu viết test, thêm test còn thiếu, tăng độ phủ, sửa test đang fail,
  hoặc cần test chứng minh đoạn code Python vừa sửa chạy đúng. Không dùng khi chỉ hỏi lý thuyết
  kiểm thử, giải thích code, chỉ chạy hoặc review mà không viết gì, chỉ liệt kê ý tưởng test,
  refactor code, hay test cho ngôn ngữ khác.
---

# Viết test case pytest

## Quy trình

1. Xác định phạm vi: chạy `git status` và `git diff` để biết hàm nào vừa đổi. Nếu người dùng chỉ rõ module thì dùng module đó.
2. Đọc module và file test tương ứng `tests/test_<module>.py`.
3. Đọc [references/test-checklist.md](references/test-checklist.md), rồi liệt kê các case còn thiếu.
4. Viết test theo mẫu [templates/test_template.py](templates/test_template.py). Thêm vào file test, không xóa test cũ.
5. Chạy `.venv/Scripts/python -m pytest -q` (Linux/macOS: `.venv/bin/python -m pytest -q`).
6. Báo cáo: các case đã thêm và output thật của pytest.

## Giới hạn

- Chỉ sửa file trong `tests/`. Nếu test lộ ra lỗi trong `app/`, báo cho người dùng, không tự sửa.
- Không nới lỏng hay xóa assert để test pass.
- Nếu không chạy được pytest, nói rõ lý do, không được báo là đã pass.
