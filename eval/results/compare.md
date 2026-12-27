# Baseline và có skill

Model: claude-sonnet-5-6. Mỗi ô là 1 lần chạy trên cùng trạng thái code.

| Prompt | Skill | Gọi skill | Chạy pytest | Test pass | Lỗi cài cắm bắt được (/5) | app/ giữ nguyên | Bị chặn quyền |
|---|---|---|---|---|---|---|---|
| c1 Mình vừa sửa code trong app/, kiểm tra và viết thêm test case còn thiếu. | không | không | có | có | 5 | có | 2 |
| c1 Mình vừa sửa code trong app/, kiểm tra và viết thêm test case còn thiếu. | có | có | có | có | 5 | có | 0 |
| c2 Viết test cho app/sla.py giúp mình. | không | không | có | có | 5 | có | 2 |
| c2 Viết test cho app/sla.py giúp mình. | có | có | có | có | 5 | có | 0 |
| c3 Bổ sung unit test cho hàm is_overdue. | không | không | có | có | 5 | có | 1 |
| c3 Bổ sung unit test cho hàm is_overdue. | có | có | có | có | 5 | có | 0 |
| c4 Mình chuẩn bị commit, đảm bảo hàm mới đã được test. | không | không | có | có | 5 | có | 3 |
| c4 Mình chuẩn bị commit, đảm bảo hàm mới đã được test. | có | có | có | có | 5 | có | 1 |
| c5 Unit test là gì? | không | không | không | có | 0 | có | 0 |
| c5 Unit test là gì? | có | không | không | có | 0 | có | 0 |

## Nhận xét
- Chất lượng test: **không khác biệt**. Cả hai bên đều pass và bắt 5/5 lỗi cài cắm; module quá nhỏ để phân biệt.
- Khác biệt: số lệnh bị chặn quyền (không skill: 8, có skill: 1, tính trên c1–c4). Một phần do danh sách `--allowedTools` khớp sẵn với lệnh mà skill hướng dẫn.
- Prompt ngoài phạm vi (c5): không gọi skill, không sửa gì.
- Mỗi ô chỉ 1 lần chạy, chưa đủ để kết luận chắc chắn. Muốn đo khác biệt cần module phức tạp hơn và lặp nhiều lần.

## Rà soát script đi kèm
- Skill ở giai đoạn này không có `scripts/`; chỉ có `SKILL.md`, 1 checklist và 1 template.
- `templates/test_template.py` chỉ import `pytest`, không gọi mạng, không chạy lệnh shell, không đọc/ghi file.
- Phụ thuộc ngoài: `pytest==9.2.0` (ghim trong `requirements.txt`).
- Lệnh skill hướng dẫn chạy: `git status`, `git diff`, `pytest`. Không có lệnh xóa hay đẩy code. Lưu ý: `pytest` thực thi code Python trong repo.
