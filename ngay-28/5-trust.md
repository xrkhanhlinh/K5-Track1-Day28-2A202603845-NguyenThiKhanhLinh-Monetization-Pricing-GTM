# Trạm 5 · Vì sao họ tin (ô 4)

Đây là kế hoạch sản phẩm đề A. Các chính sách dưới đây là **đề xuất điều kiện pilot**, chưa phải cam kết đã được nhà cung cấp ký hoặc hệ thống đã thực thi. Bản nháp đối soát, rủi ro, luật dừng và dữ liệu nằm trong [EVIDENCE_PACK.md](EVIDENCE_PACK.md).

## Ba câu người duyệt mua luôn hỏi

### 1. AI có bịa không, nói sai với khách thì sao?

AI có thể sai. Đề A cho containment 70% nhưng không cho tỷ lệ câu trả lời đúng, nên không được gọi 70% là độ chính xác. Trợ lý dự kiến chỉ trả lời từ bảng học phí/lịch học được trung tâm duyệt; thiếu nguồn, nguồn hết hạn, khách yêu cầu người hoặc có ưu đãi ngoài quy định thì chuyển tư vấn viên. Không tự sửa học phí hoặc cam kết đầu ra. Học phí và lịch phải có mã phiên bản trong log.

Startup dự kiến QA 5% cuộc thử, tương đương 150 cuộc/tháng, và xem mọi khiếu nại. Khi phát hiện báo sai học phí hoặc xác nhận lịch không tồn tại, dừng tự động cho nhóm nội dung liên quan, chuyển người, thông báo trung tâm và sửa nguồn trước kiểm thử lại. Startup chịu điều tra lỗi sản phẩm và điều chỉnh hóa đơn cho job sai; trung tâm chịu phê duyệt nguồn và xử lý tư vấn ca khó. Phân chia trách nhiệm, cơ chế khắc phục và giới hạn bồi hoàn phải chốt trong hợp đồng trước pilot. Chưa có eval thật để bảo đảm chất lượng này đã đạt.

### 2. Dữ liệu có bị dùng để huấn luyện mô hình không?

Luồng dữ liệu đề xuất: tin nhắn từ Zalo OA/fanpage đi qua máy chủ xử lý, gửi phần văn bản tối thiểu cần thiết đến API mô hình, rồi lưu log đã giảm dữ liệu cá nhân. Số điện thoại, tên phụ huynh, thông tin trẻ em không cần cho câu trả lời phải được loại hoặc mã hóa định danh trước khi gọi API; thông tin liên hệ cho lịch học thử được giữ trong hệ thống của trung tâm theo thỏa thuận.

Điều kiện mua là **không dùng dữ liệu khách để huấn luyện**. Hiện chưa chọn nhà cung cấp API, chưa có DPA hoặc bằng chứng cấu hình, vì vậy chưa thể khẳng định điều này đã được bảo đảm. Trước gửi dữ liệu thật phải có danh sách bên xử lý phụ, điều khoản no-training, vị trí xử lý, thời hạn lưu và quyền xóa bằng văn bản; thử bằng dữ liệu tổng hợp trước. Nếu nhà cung cấp không đáp ứng thì không đưa dữ liệu thật vào pilot. Bản nháp chính sách không thay thế xác nhận từ nhà cung cấp hoặc rà soát cần thiết.

### 3. Công ty bạn ngừng hoạt động thì dữ liệu ở đâu, lấy lại thế nào?

Trung tâm giữ quyền quản trị tài khoản Zalo OA/fanpage và tài liệu nguồn. Đề xuất cung cấp xuất hội thoại, trạng thái chuyển người, kết quả đối soát và lịch hẹn dưới dạng CSV/JSON từ tài khoản có quyền; không phụ thuộc người sáng lập trả lời thủ công. Dữ liệu phía startup dự kiến nằm ở máy chủ dịch vụ và bản sao lưu có phân quyền; địa điểm lưu thực tế phải được ghi sau khi chọn hạ tầng.

Trước pilot phải thử xuất và đọc lại dữ liệu tổng hợp. Đề xuất thông báo ngừng dịch vụ trước 30 ngày khi có thể, có cửa sổ 30 ngày để tải dữ liệu; khi chấm dứt thì thu hồi khóa API và xóa dữ liệu hoạt động, bản sao lưu hết hạn tối đa 30 ngày sau xóa. Chưa có hạ tầng và kiểm thử để hứa chức năng này đã sẵn sàng. Việc tài khoản nguồn thuộc trung tâm giúp họ vẫn tiếp tục trả lời bằng người khi dịch vụ dừng đột ngột.

## Bộ bằng chứng

| Tài sản | Trả lời câu gì | Nguồn trong khóa | Trạng thái | Nội dung cụ thể, hoặc người làm + deadline |
|---|---|---|---|---|
| Báo cáo eval | Đúng bao nhiêu %, ca nào chuyển người | Day 21 | Chưa có | Linh phụ trách trước 18/12/2026: thiết kế bộ câu hỏi có ca học phí sai, hết hạn, yêu cầu người và lịch lỗi; eval trên tập giữ lại, báo đúng/sai, containment và reopen. 70% hiện chỉ là số đề A, không tự nhận đã chạy eval. |
| Rủi ro và trách nhiệm | Ai chịu khi sai, quyền dừng ở đâu | Day 22 | Đã có | EVIDENCE_PACK.md mục 2 có bản nháp phân công rủi ro và trách nhiệm startup/trung tâm. Chưa phải tài sản Day 22 đã duyệt; Linh xin người duyệt pilot xác nhận trước 19/12/2026. |
| Chuỗi cổng, luật dừng | Sai thì rút lại thế nào | Day 23 | Đã có | EVIDENCE_PACK.md mục 3 có cổng trước pilot, quy tắc tắt nhóm nội dung sai và điều kiện mở lại. Đây là đặc tả viết mới, chưa triển khai hoặc diễn tập; Linh thử trước 20/12/2026. |
| Kinh tế đơn vị | Bạn có sống đủ lâu để phục vụ tôi không | Day 24, Trạm 3 hôm nay | Đã có | 3-cost-price.xlsx và 3-cost-price.md có bốn lớp chi phí, 2.100 job, biên 69,66%, ngưỡng 53,10% và so API gấp đôi. Số liệu giả định, chưa chứng minh runway hoặc lợi nhuận ròng. |
| Operating dashboard | Bạn có biết mình đang tốt hay xấu không | Day 27 | Chưa có | Linh phụ trách trước 22/12/2026: dựng dashboard từ log thật theo danh mục EVIDENCE_PACK.md mục 5; thử cảnh báo và lưu ảnh/chứng cứ. Bảng chỉ số đề xuất không được gọi là dashboard Day 27 đã vận hành. |
| Báo cáo cho người giữ tiền | Họ thấy giá trị bằng ngôn ngữ của họ | Hôm nay | Đã có | Bảng báo cáo mẫu ngay dưới có bốn chỉ số từ Excel, ghi rõ là tình huống đề A. Có thể dùng làm mẫu gửi tháng sau, chưa có báo cáo khách thật. |

Các tệp Day 21–27 gốc chưa được cung cấp trong repo này. Ghi nguồn trong khóa để chỉ mối liên hệ phương pháp, không khẳng định sở hữu các bài đó. No-training, chọn bên xử lý và kiểm thử xuất/xóa do Linh phụ trách trước 20/12/2026, là cổng bắt buộc dù nằm ngoài sáu dòng tài sản.

## Báo cáo tháng gửi người giữ tiền

| Con số | Giá trị mẫu một tháng | Vì sao người giữ tiền quan tâm |
|---|---|---|
| Hội thoại AI tự xử lý xong | 2.100 trên 3.000 cuộc thử, toàn tháng | Thấy khối lượng tư vấn đã được nhận; chưa suy thành lượng riêng ca tối. cost!B8 và B6. |
| Ca vẫn cần tư vấn viên của trung tâm | 900 ca, tương đương khoảng 90 giờ/tháng | Biết vẫn phải bố trí người, không bị hứa thay hoàn toàn hai nhân viên. cost!H7 và H10. |
| Hóa đơn theo job đã đối soát | 12.600.000đ cho 2.100 job ở giá 6.000đ | Kiểm được số tiền phải trả và các job có tranh chấp. price!B18, B7 và B6. |
| Lịch học thử được đặt qua trợ lý | 180 lịch theo đề A | Theo dõi đầu việc tuyển sinh; cần đối chiếu lịch thực và không gọi đây là đăng ký tăng thêm nhờ AI. price!H6. |

Đây là báo cáo mẫu bằng số giả định. Trước gửi khách phải thay bằng kỳ, số thực đã đối soát và danh sách ngoại lệ; không đưa biên lợi nhuận của startup thay cho giá trị khách nhận.
