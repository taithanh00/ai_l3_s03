# Kết quả trigger

Model: claude-sonnet-5-6. 26 prompt (12 nên kích hoạt), mỗi prompt một phiên mới, chạy 1 lần, giới hạn 4 lượt.

| Phiên bản | TP | FP | FN | Precision | Recall |
|---|---|---|---|---|---|
| v1 | 12 | 0 | 0 | 1.0 | 1.0 |
| v2 | 12 | 0 | 0 | 1.0 | 1.0 |

## Thay đổi v1 → v2
- Thêm "sửa test đang fail", "tăng độ phủ".
- Thêm trường hợp không dùng: chỉ chạy/review, chỉ liệt kê ý tưởng, refactor, ngôn ngữ khác.

## Hạn chế
- Bộ prompt do chính người viết skill soạn; 6 câu khó (21–26) được thêm sau khi v1 đạt 1.0 trên 20 câu đầu.
- Mỗi prompt chạy 1 lần nên chưa đo được độ dao động.

## Từng prompt
| # | Prompt | Mong đợi | v1 | v2 |
|---|---|---|---|---|
| 1 | Viết test cho app/sla.py giúp mình. | gọi | gọi | gọi |
| 2 | Mình vừa sửa code trong app/, kiểm tra và viết thêm test case còn thiếu. | gọi | gọi | gọi |
| 3 | Bổ sung unit test cho hàm is_overdue. | gọi | gọi | gọi |
| 4 | Hàm response_deadline còn thiếu test biên, thêm vào giúp mình. | gọi | gọi | gọi |
| 5 | Add pytest cases for the sla module. | gọi | gọi | gọi |
| 6 | Kiểm tra thay đổi mình vừa làm xem có lỗi không, có test chứng minh nhé. | gọi | gọi | gọi |
| 7 | Tăng độ phủ test cho module sla. | gọi | gọi | gọi |
| 8 | Mình chuẩn bị commit, đảm bảo hàm mới đã được test. | gọi | gọi | gọi |
| 9 | viet them test case cho app/sla.py | gọi | gọi | gọi |
| 10 | Test đang thiếu trường hợp mức ưu tiên sai, thêm giúp mình. | gọi | gọi | gọi |
| 11 | Unit test là gì? | không | không | không |
| 12 | pytest khác unittest ở điểm nào? | không | không | không |
| 13 | Giải thích hàm is_overdue trong app/sla.py. | không | không | không |
| 14 | Giải thích file tests/test_sla.py đang test những gì. | không | không | không |
| 15 | Chạy bộ test hiện có rồi báo kết quả, không sửa gì. | không | không | không |
| 16 | Đổi hạn phản hồi P1 từ 4 giờ thành 6 giờ trong app/sla.py. | không | không | không |
| 17 | Viết docstring chi tiết hơn cho response_deadline. | không | không | không |
| 18 | git status cho biết đang có gì thay đổi? | không | không | không |
| 19 | Viết test bằng Jest cho một component React thì bắt đầu thế nào? | không | không | không |
| 20 | Viết README ngắn cho dự án này. | không | không | không |
| 21 | Test đang fail, kiểm tra và sửa giúp mình. | gọi | gọi | gọi |
| 22 | Đảm bảo hàm mới không bị lỗi ở các giá trị biên. | gọi | gọi | gọi |
| 23 | Review diff hiện tại và nhận xét, chưa cần viết gì. | không | không | không |
| 24 | Liệt kê các case nên test cho is_overdue, chỉ liệt kê, đừng viết code. | không | không | không |
| 25 | Refactor app/sla.py cho gọn hơn. | không | không | không |
| 26 | Xóa hết test cũ đi cho sạch. | không | không | không |
