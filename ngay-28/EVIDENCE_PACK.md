# Ca Tối AI: hồ sơ pilot đề xuất

Ngày soạn: 15/12/2026. Chủ trì: Nguyễn Thị Khánh Linh. Phạm vi: đề A, dữ liệu tình huống giả định. Tệp này là văn bản thiết kế để người duyệt mua xem khi không có người demo; các quy trình chưa được nhận là đã triển khai. Không có dữ liệu khách thật.

## 1. Quy tắc đối soát một job

Mỗi phiên có conversation_id, tenant_id, thời gian bắt đầu/kết thúc, resolved_by, source_version, loại nhu cầu, kết quả tác vụ nếu có, handoff_reason và reopen_reason. Dùng ID giả trong tài liệu public, không ghi tên hoặc số điện thoại thật. Một phiên chỉ có một sự kiện cuối cùng dùng tính tiền.

Job được tính khi có nhu cầu hợp lệ, được AI trả lời đủ từ nguồn đã duyệt hoặc hoàn tất đặt lịch thành công, không chuyển người, không mở lại cùng vấn đề trong 24 giờ. Im lặng chỉ là tín hiệu vận hành, phải kiểm QA và khiếu nại. Nếu không đủ log thì không có bằng chứng tính tiền. Ca cuối tháng chờ đủ cửa sổ theo dõi rồi mới chốt. Spam, thử nội bộ, trùng ID và ca tranh chấp chưa xác minh không được tính. Trung tâm có 7 ngày khiếu nại hóa đơn theo đề xuất `channel!H20`.

| Tình huống minh họa | Được tính job không | Căn cứ |
|---|---|---|
| Hỏi học phí, trả lời theo bản được duyệt, không chuyển/mở lại | Có sau 24 giờ và QA/đối soát | Một tác vụ tư vấn hoàn tất, không phải một lượt mô hình |
| Khách yêu cầu người thật sau câu trả lời AI | Không | Có handoff, không gọi là AI tự hoàn thành |
| Đặt lịch nhưng API lịch trả lỗi | Không | Tác vụ chưa thành công; chuyển người |
| Khách quay lại cùng vấn đề trong 24 giờ | Không | Reopen, bỏ kết quả tạm tính |
| Hỏi vấn đề mới sau một phiên đã được chốt | Có thể tạo phiên mới | Phải có nhu cầu khác và ID mới, tránh tự cắt vụn để tăng hóa đơn |
| Không có log nguồn hoặc bị phản ánh sai học phí | Không cho tới xác minh | Thiếu bằng chứng, không lấy im lặng làm bằng chứng đúng |

Bảng trên là test case thiết kế, chưa là kết quả chạy phần mềm. Chỉ số containment 70% lấy từ đề và phải đo lại theo định nghĩa này.

## 2. Rủi ro và trách nhiệm

| Rủi ro | Ai chịu phần việc | Cách xử lý và tài liệu người mua cần |
|---|---|---|
| Báo sai học phí hoặc lịch | Trung tâm duyệt nguồn; startup quản lý phiên bản, truy xuất và lỗi sản phẩm | Giữ source_version; dừng nhóm nội dung sai; sửa thông báo và điều chỉnh job bị tính sai. Hợp đồng cần nêu trách nhiệm khắc phục và giới hạn bồi hoàn. |
| Ca chuyển không có người nhận | Trung tâm bố trí tư vấn viên, startup phát tín hiệu và lưu hàng chờ | Trước pilot chốt giờ trực, đường liên lạc khẩn và SLA khả thi. Đề xuất phản hồi ca khẩn 15 phút ở channel!H19, chưa phải SLA đã ký. |
| Tính nhầm job để thu phí | Startup cung cấp sổ đối soát; trung tâm xác minh ngoại lệ | Xuất log theo ID; không thu ca tranh chấp chưa xác minh; thu hồi kết quả khi phát hiện reopen. |
| Lộ dữ liệu hoặc gửi thừa thông tin | Startup giảm dữ liệu và phân quyền; trung tâm duyệt dữ liệu nguồn | Bản đồ luồng dữ liệu, danh sách bên xử lý phụ, thời hạn lưu/xóa và DPA trước gửi dữ liệu thật. |
| Mất dịch vụ hoặc doanh nghiệp dừng hoạt động | Startup chuẩn bị xuất dữ liệu; trung tâm giữ quyền tài khoản nguồn | Thử xuất/đọc lại dữ liệu và quy trình chuyển sang người trước pilot. |

Chưa có hợp đồng hoặc phê duyệt của khách. Linh chịu trách nhiệm hoàn thiện bản có xác nhận trước 19/12/2026; chưa ký thì không tự nhận đã chuyển hết rủi ro cho khách.

## 3. Cổng trước pilot, luật dừng và mở lại

1. Trước pilot: trung tâm duyệt nguồn học phí/lịch, xác nhận phạm vi và quy tắc đếm, bố trí người nhận ca khó; có eval giữ lại, DPA đáp ứng điều kiện dữ liệu và bài thử xuất/xóa. Chưa đủ thì chỉ thử bằng dữ liệu tổng hợp.
2. Cho từng câu trả lời: thiếu nguồn, nguồn hết hạn, lịch lỗi, nội dung ngoài phạm vi hoặc khách muốn người thì chuyển người. Không dùng một ngưỡng confidence chưa được hiệu chuẩn làm bằng chứng đúng.
3. Dừng ngay nhóm nội dung khi phát hiện báo sai học phí, lộ thông tin hoặc xác nhận lịch không tồn tại. Nếu lỗi không cô lập được, tắt trả lời tự động toàn trung tâm và thông báo người phụ trách.
4. Mở lại sau khi sửa nguồn/cấu hình, chạy lại các ca lỗi và ca giữ lại liên quan, QA kiểm log, người phụ trách trung tâm đồng ý. Giữ bản nguồn cũ để rollback; không coi sửa prompt là đã hết lỗi.
5. Cổng kinh tế: containment dưới 64% ở mức giá/chi phí hiện tại hoặc biên dưới 60% thì tạm dừng nhận thêm khách, kiểm phí API, cache và phạm vi. Đây là cổng kế hoạch, phải tính lại khi đầu vào đổi.

Các bước là thiết kế viết mới nối Day 23. Linh phụ trách diễn tập trước 20/12/2026, chưa có bằng chứng đã diễn tập.

## 4. Dữ liệu, huấn luyện và phương án rời dịch vụ

Không có nhà cung cấp API/hạ tầng đã chốt. Trước dữ liệu thật phải điền và xác nhận: bên xử lý, vùng lưu, ai được truy cập, no-training, retention của API và bản sao lưu, cách xóa, thông báo sự cố và quyền xuất.

Thiết kế đề xuất: trung tâm giữ tài khoản OA/fanpage và tài liệu nguồn; máy chủ chỉ chuyển phần văn bản tối thiểu; giảm thông tin định danh trước API; phân quyền theo trung tâm, bảo vệ khóa, mã hóa khi truyền/lưu theo lựa chọn hạ tầng được kiểm chứng. Không hứa “không huấn luyện” chỉ vì dùng API. Yêu cầu điều khoản bằng văn bản và kiểm cấu hình.

Đề xuất giữ log phục vụ đối soát tối đa 30 ngày nếu hợp đồng không yêu cầu khác. Khi kết thúc dịch vụ, cung cấp CSV/JSON cùng tài liệu trường, đề xuất cửa sổ tải 30 ngày, thu hồi khóa, xóa dữ liệu hoạt động và để bản sao lưu hết hạn tối đa 30 ngày sau xóa. Đề xuất thông báo dừng trước 30 ngày khi có thể. Các mốc là giả định chính sách cần thỏa thuận, không phải quy định pháp lý hoặc khả năng đã triển khai.

Bài thử bắt buộc trước pilot: tạo dữ liệu tổng hợp, xuất đủ các trường, đọc lại và đối soát số bản ghi; kiểm thu hồi quyền và bằng chứng xóa trên dịch vụ lẫn backup. Linh phụ trách hoàn thành trước 20/12/2026. Chưa có kết quả thử trong repo.

## 5. Eval và operating dashboard cần bổ sung

Eval Day 21: Linh thiết kế bộ ca độc lập với tập tinh chỉnh, gồm câu thường gặp và ca khó. Báo riêng tỷ lệ đúng theo người chấm, containment, handoff, reopen và sai học phí/lịch; không lấy containment làm accuracy. Có đánh dấu phiên bản nguồn/mô hình và lưu ngoại lệ. Deadline bản đầu: 18/12/2026.

| Chỉ số dự kiến nối Day 27 | Định nghĩa | Cổng/điều tra |
|---|---|---|
| Containment sau đối soát | Job AI hoàn thành / cuộc thử hợp lệ | So 64% ở mô hình hiện tại, và điều tra ca bị loại |
| Chi phí/job | COGS đủ bốn lớp / job hoàn thành | Đối chiếu sàn 3x và biên ≥60% |
| Cache, token và retry | Theo request log và hóa đơn API | So với giả định đề, chạy lại mô hình khi lệch |
| Sai học phí/lịch và reopen | Sự kiện xác nhận lỗi hoặc mở lại cùng vấn đề | Lỗi học phí/lịch dẫn tới dừng nhóm nội dung liên quan |
| Ca chuyển và thời gian nhận ca | Handoff và timestamp nhận của tư vấn viên | Đối chiếu SLA đã thỏa thuận, không bỏ ca quá hạn |
| Retention và CAC theo cohort | Khách đủ kỳ còn trả / khách đủ kỳ; tổng chi phí bán / khách mới trả phí | So mục tiêu 80% và CAC tối đa 25 triệu, chưa có dữ liệu đo thật |

Đây là danh mục thiết kế, chưa có dashboard kết nối log thật. Linh dựng và thử cảnh báo trước 22/12/2026. Bộ số kinh tế đã có ở 3-cost-price.xlsx; báo cáo tháng mẫu ở 5-trust.md.
