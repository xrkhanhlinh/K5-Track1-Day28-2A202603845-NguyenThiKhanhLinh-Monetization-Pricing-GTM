# Trạm 1 · Ai trả tiền (ô 1)

**Bài A: Ca Tối AI — trợ lý tư vấn cho trung tâm tiếng Anh.** Số tình huống lấy từ đề A, không phải dữ liệu khách thật. Sản phẩm xử lý câu hỏi thường gặp cả tháng, ưu tiên khoảng trống ngoài giờ. 3.000 hội thoại là tổng tháng; 45% ngoài giờ tương ứng 1.350 hội thoại (`cost!H4:H5`).

## Hai câu định vị

| Kiểu | Câu định vị | Túi tiền (phần mềm / nhân sự / vận hành) | Ai duyệt chi | Khách đem bạn ra so với |
|---|---|---|---|---|
| Câu A · công cụ, nền tảng | Công cụ chatbot AI trả lời học phí, lịch khai giảng và hỗ trợ đặt lịch trên Zalo OA, fanpage của trung tâm tiếng Anh. | Phần mềm | Giám đốc trung tâm, sau đề xuất của trưởng bộ phận tuyển sinh | Chatbot theo gói, CRM và công cụ trả lời tự động sẵn có |
| Câu B · nhận một phần việc đang có người làm | Trợ lý nhận phần tư vấn tin nhắn thường gặp, ưu tiên buổi tối và cuối tuần, rồi chuyển ca khó cho tư vấn viên của trung tâm. | Nhân sự | Giám đốc trung tâm đang duyệt ngân sách tư vấn tuyển sinh | Giờ trực tin nhắn của tư vấn viên và phần thuê ngoài |

## Câu được chọn

- Chọn: B
- Lý do theo túi tiền: Túi nhân sự có người chịu trách nhiệm và neo chi phí sẵn: hai tư vấn viên ca tối, mỗi người 9 triệu đồng/tháng theo đề A. Giám đốc dễ đánh giá phần việc được nhận hơn một danh sách tính năng phần mềm. Chỉ dùng 18 triệu đồng làm neo ngân sách; chưa chứng minh có thể cắt hai vị trí hoặc tiết kiệm toàn bộ khoản đó.

## Lần ngược 4 bước

| Bước | Câu trả lời |
|---|---|
| 1. Việc nào | Trả lời học phí, lịch khai giảng, điều kiện kiểm tra trình độ và hỗ trợ đặt lịch học thử qua tin nhắn. |
| 2. Hôm nay ai làm | Tư vấn viên tuyển sinh của trung tâm, gồm ca tối và cuối tuần. |
| 3. Đang tốn bao nhiêu (tiền, giờ công, khách mất) | Đề A: 2 × 9.000.000 = 18.000.000đ/tháng cho ca tối. 45% của 3.000 = 1.350 cuộc ngoài giờ. Theo giả định hoàn thành 70% cả tháng vẫn còn 900 ca chuyển, khoảng 90 giờ người/tháng. Chưa đo khách bị mất hoặc giờ tiết kiệm thực. |
| 4. Ai duyệt khoản đó | Giám đốc trung tâm phê duyệt chi; trưởng tuyển sinh xác nhận chất lượng và bố trí người nhận ca khó. |

## Phạm vi: nói thật

| Việc người đang làm | Sản phẩm nhận / Vẫn để người | Ghi chú |
|---|---|---|
| Trả lời thông tin học phí, lịch học từ tài liệu đã duyệt | Sản phẩm nhận | Chỉ dùng phiên bản trung tâm duyệt; thiếu nguồn hoặc nguồn hết hạn thì chuyển người. |
| Giải thích quy trình kiểm tra trình độ, thu nhu cầu học | Sản phẩm nhận | Chỉ thu thông tin tối thiểu theo đồng ý của khách. |
| Hỗ trợ đặt lịch học thử còn chỗ | Sản phẩm nhận | Chỉ xác nhận khi hệ thống lịch trả thành công; lỗi thì tạo phiếu chuyển người. |
| Tư vấn trường hợp đặc biệt, giảm học phí, cam kết đầu ra | Vẫn để người | Không tự hứa ưu đãi hoặc bảo đảm trình độ. |
| Nhận ca khách yêu cầu người thật, khiếu nại, nội dung nhạy cảm | Vẫn để người | Trung tâm chịu công xử lý theo biến thể HITL A. |
| Chốt đăng ký, thu tiền và xử lý hoàn tiền | Vẫn để người | Không quy học viên đăng ký hoặc doanh thu khóa học thành kết quả do AI tạo ra. |

## Định nghĩa một job

- Một job là: Một phiên hội thoại tư vấn có nhu cầu hợp lệ được AI xử lý đủ theo nguồn trung tâm duyệt hoặc xác nhận lịch thành công, không chuyển người, và trong 24 giờ sau câu trả lời cuối không phát sinh mở lại cùng vấn đề; một phiên chỉ được tính một lần sau đối soát vào số job hoàn thành. Đây là đơn vị đo chất lượng/chi phí, khác đơn vị tính tiền Usage.

| Phép kiểm | Trả lời |
|---|---|
| Khách có coi đó là giá trị không (không phải "một lần gọi API")? | Có: một nhu cầu được xử lý xong để tư vấn viên không cần trả lời tiếp. Số lượt mô hình bên trong không làm tăng hóa đơn. |
| Đếm tự động được không? Đếm bằng gì? | Có thể đếm qua conversation_id, trung tâm, resolved_by=AI, trạng thái tác vụ, phiên bản nguồn, cờ handoff và sự kiện reopen cùng vấn đề trong 24 giờ. Đã thử bộ đếm với log tổng hợp và mốc trước/đúng/sau 24 giờ; chưa có log OA hoặc LLM production. |
| Viết thành câu chặt được không? | Chỉ tính phiên đủ điều kiện, không chuyển người, không mở lại trong cửa sổ 24 giờ. Loại spam, phiên thử nội bộ, trùng ID, ca không có nguồn và ca tranh chấp chưa xác minh; phiên cuối tháng được chốt sau cửa sổ theo dõi. |

**Giới hạn cần kiểm chứng:** Im lặng không chứng minh khách hài lòng. Pilot phải lấy mẫu QA, xem ca mở lại và cho phép trung tâm khiếu nại trong 7 ngày trước chốt hóa đơn Usage (`channel!H20`). Containment 70% của đề chỉ là giả định cho chính quy tắc này, phải đo lại bằng eval thật. Báo giá áp dụng phân khúc 2.500–3.000 cuộc thử/tháng; vượt công suất 3.000 cần thỏa thuận mới, không chạy vô hạn (`price!H17:H19`).

## Đơn vị tính tiền Usage

Một cuộc hợp lệ được tính một lần theo `(tenant_id, conversation_id)` khi hệ thống đã phản hồi hoặc chuyển tư vấn viên kèm ngữ cảnh. Cùng phiên có nhiều lượt API vẫn là một đơn vị; không đếm spam, demo nội bộ, trùng, hoặc lỗi trước phản hồi. Một phiên chuyển người có thể là Usage dù không phải job AI hoàn thành. Khách phải được giải thích và đồng ý điều này trước mua. Phí là 4.200đ/cuộc, tối đa 3.000 cuộc hợp lệ/tháng; vượt quota cần thỏa thuận mới.

Bộ đếm tham chiếu đã chạy trong `scripts/pilot_reference.py` và `evidence/ledger_test_results.json`, gồm trùng phiên, spam/demo, lỗi trước phản hồi, khóa theo trung tâm và ca mở lại/chuyển người muộn. Kết quả này dùng dữ liệu tổng hợp, chưa xác minh adapter Zalo OA/fanpage.
