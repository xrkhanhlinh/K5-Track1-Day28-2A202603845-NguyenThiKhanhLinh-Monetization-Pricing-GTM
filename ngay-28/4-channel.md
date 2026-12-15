# Trạm 4 · Gặp khách ở đâu (ô 3)

## Pain moment

| Phần | Của bạn |
|---|---|
| Mấy giờ | 21h30 một tối trong tuần hoặc cuối tuần thiếu người trực. |
| Khách đang làm gì | Giám đốc/trưởng tuyển sinh thấy tin hỏi học phí, lịch học thử chưa được trả lời. |
| Đang nhìn vào app, kênh nào | Hộp thư Zalo OA và fanpage của chính trung tâm. |

Giờ là giả thuyết cần phỏng vấn. 3.000 cuộc là cả tháng; 45% ngoài giờ tương đương 1.350, không lấy 2.100 cuộc tự xong cả tháng làm số riêng ca tối.

## Điểm nhúng

- Sản phẩm nằm ở: Luồng tin nhắn của Zalo OA và fanpage trung tâm, có chuyển tư vấn viên kèm ngữ cảnh. Đây là bề mặt sản phẩm; kênh bán duy nhất vẫn là founder bán trực tiếp.

Quyền API và phí tích hợp chưa được kiểm trong môi trường thật. Không coi code tham chiếu local là adapter đã chạy trên nền tảng.

## Tiền nuôi kênh

| Con số | Giá trị | Ở đâu trong file |
|---|---|---|
| Doanh thu một khách mỗi tháng | 12.600.000đ =3.000×4.200đ Usage | channel, B13 |
| Doanh thu một khách mỗi tháng (USD) | 484,62 USD theo tỷ giá đề 26.000đ | channel, B14 |
| Ngân sách CAC | 105.130.059,26đ = doanh thu × biên gộp ×12 | channel, B16 |
| Chi phí thật để có một khách bằng người đi bán | 25.000.000đ theo đề A | channel, B6 |
| Ngân sách CAC ÷ chi phí thật (lần) | 4,21 lần | channel, B17 |
| Biên lãi gộp nếu chia doanh thu cho đối tác | 56,47% trên doanh thu thuần sau chia 30% | channel, B18 |

- Kết luận vùng chết: 484,62 USD nằm trong khoảng kinh nghiệm 50–1.000 USD/tháng. Ngân sách CAC vẫn gấp 4,21 chi phí bán trực tiếp nên mức doanh thu chưa đủ để bác bỏ Sales-led; phải kiểm chứng CAC, retention và tiền mặt trả trước.

Hoàn vốn CAC khoảng 2,85 tháng nếu không churn và thu tiền đều. Ngân sách 12 tháng là trần kinh tế, không phải vốn sẵn có. Dự toán thu hút 8 khách ở CAC 25 triệu cần tới 200 triệu đồng. EduManager là tên giả; phương án chia 30% cần khoảng 4.050,23 cuộc/tháng để giữ biên sau chia 60%, vượt quota 3.000. Không chọn đối tác.

## Kênh 90 ngày

- Kênh: Sales-led
- Lý do bằng số: Founder bán cho giám đốc trung tâm có 2.500–3.000 cuộc hợp lệ/tháng; hóa đơn mẫu 12,6 triệu, CAC đề 25 triệu, ngân sách CAC 105.130.059,26đ. Học cách mua và đối soát usage trước mở rộng.
- Tên công ty đối tác: Không áp dụng; EduManager chỉ là phép so theo đề.
- Đối tác được gì ngoài hoa hồng: Không áp dụng vì không chọn partner-led.
- Nếu họ bỏ mình ngày mai, họ mất gì: Không áp dụng vì không chọn partner-led.

## Kế hoạch 90 ngày

| Chặng | Mục tiêu bằng số | Người chịu trách nhiệm | Làm gì, thu dữ liệu hay chỉ số gì |
|---|---|---|---|
| Tháng 1 · học sâu với ít khách, làm tận tay | 16/12/2026–15/01/2027: tiếp cận 20 trung tâm, 3 pilot trả phí đủ điều kiện. | Nguyễn Thị Khánh Linh phụ trách phỏng vấn/bán, bố trí vai trò QA và tích hợp trước pilot. | Trong 14 ngày xác nhận 3 lịch pilot cam kết trả phí; kiểm WTP, quota, người duyệt, mẫu log. Trước dữ liệu thật phải qua eval LLM, hợp đồng và dữ liệu. Cần một kỳ đầy đủ để đối chiếu tháng. |
| Tháng 2–3 · nhân rộng qua kênh đã chọn | Đến 15/03/2027: 8 khách trả phí lũy kế, retention đủ kỳ ≥80%, CAC ≤25 triệu/khách. | Linh phụ trách pipeline/CAC; vai trò vận hành đối soát chất lượng và ledger. | Cùng kênh trực tiếp, cùng ngách. Theo dõi volume, chi phí/cuộc, containment, reopen, cache, ca sai và cohort. Dashboard local đã có, phải nhập số thực và xuất lại khi nguồn đổi. |
| Tháng 4 trở đi · chỉ mở rộng sau khi thắng rõ một ngách | Từ 16/03/2027: chỉ xét mở rộng sau 2 tháng liên tiếp volume ≥2.500, biên ≥60%, CAC ≤25 triệu, retention đủ kỳ ≥80% và không lỗi nghiêm trọng chưa xử lý. | Linh duyệt dựa trên QA, sổ đối soát và vốn CAC. | Không qua cổng thì sửa sản phẩm/chi phí/định vị trong ngách. Không lấy tỷ lệ xanh của bộ test tổng hợp để cho phép mở rộng thật. |

Mục tiêu là giả định quản trị. Dashboard ở `evidence/OPERATING_DASHBOARD.xlsx`; trường production/cohort chưa có số để trống và hiển thị n.a. Nếu 14 ngày không có 3 cam kết từ 20 trung tâm thì bác bỏ nhu cầu/đóng gói trước khi chi thêm.
