# Phụ lục xử lý dữ liệu Ca Tối AI — dự thảo pilot

Phiên bản 1.0, ngày 15/12/2026. **Chưa ký, chưa có hiệu lực.** Văn bản phục vụ thảo luận mua hàng cho đề A; tên pháp nhân, người đại diện và cloud sẽ được xác nhận trước dữ liệu thật, không tự tạo thông tin để điền hợp đồng.

## 1. Vai trò và chỉ dẫn

Trung tâm tiếng Anh tham gia pilot quyết định mục đích và phạm vi dữ liệu tư vấn; đơn vị vận hành Ca Tối AI xử lý theo chỉ dẫn được thống nhất. Nguyễn Thị Khánh Linh là người phụ trách hồ sơ học tập, chưa được nhận là đại diện của một công ty đã thành lập. Nhà cung cấp model tham chiếu là Anthropic API thương mại trực tiếp; cloud của startup chưa được chọn.

Chỉ dẫn đề xuất: tiếp nhận tin nhắn hợp lệ, trả lời nguồn đã duyệt, hỗ trợ lịch học thử, chuyển tư vấn viên và đối soát Usage. Không sử dụng để huấn luyện riêng, bán/chia sẻ quảng cáo hoặc chấm điểm trẻ em. Ngoài phạm vi phải được trung tâm chấp thuận trước. Dữ liệu demo hiện tại hoàn toàn tổng hợp và không gửi API.

## 2. Danh mục và tối thiểu hóa

| Dữ liệu | Dùng để làm gì | Giới hạn đề xuất |
|---|---|---|
| tenant_id, conversation_id, thời gian, trạng thái | Định tuyến, phân quyền, đối soát | Dùng ID giả danh trong log kỹ thuật và xuất bản; không dùng ID chứa số điện thoại |
| Tin nhắn và loại nhu cầu | Trả lời/triage | Chỉ gửi đoạn cần thiết tới model; loại thông tin liên hệ/định danh không phục vụ câu trả lời |
| Nguồn học phí, lịch và phiên bản | Trả lời có căn cứ | Trung tâm duyệt; nguồn thiếu/hết hạn thì chuyển người |
| Trạng thái tác vụ, lịch hẹn, handoff/reopen | Xác nhận quy trình và chất lượng | Không ghi “đặt thành công” khi tool không xác nhận; không tự gọi học viên đăng ký là outcome của AI |
| Trường liên hệ phục vụ lịch | Chuyển cho tư vấn viên theo đồng ý phù hợp | Ưu tiên giữ ở hệ thống trung tâm; không đưa vào bản public hoặc feedback nhà cung cấp |

Không thu thông tin sức khỏe, tài chính hoặc dữ liệu nhạy cảm khác chỉ để tư vấn học phí. Khi phát hiện dữ liệu ngoài phạm vi cần hạn chế xử lý và chuyển người theo quy trình đã duyệt.

## 3. Bên xử lý phụ, nơi lưu và huấn luyện

Đã đối chiếu chính sách commercial Anthropic trong VENDOR_REVIEW.md. API mặc định no-training có ngoại lệ feedback/đồng ý; DPA tích hợp khi chấp nhận Commercial Terms. Đây là căn cứ thẩm định, chưa phải xác nhận tài khoản dự án đã được chấp nhận. Không dùng chính sách consumer hoặc nhà cung cấp trung gian thay cho điều khoản tài khoản thực.

Trước pilot, phải xác nhận đơn vị vận hành có thẩm quyền, cloud/region và danh sách bên xử lý phụ áp dụng. Không nhận dữ liệu chỉ nằm ở Việt Nam khi chưa có bằng chứng. Việc thay bên xử lý hoặc phạm vi sử dụng phải theo cơ chế thông báo/chấp thuận trong hợp đồng áp dụng.

## 4. Quyền truy cập và an ninh đề xuất

Phân quyền theo trung tâm và vai trò; token thu hồi được; hạn chế quyền quản trị và sao lưu. Bảo vệ khóa API ngoài repo và log, dùng kết nối mã hóa và mã hóa lưu trữ theo hạ tầng được chọn. Các yêu cầu này cần bằng chứng cấu hình thật, không được gọi là đã triển khai chỉ vì có trong dự thảo.

Đã thử local: người A không xuất được dữ liệu B, quyền A bị thu hồi không đọc/xuất tiếp được, xóa A không ảnh hưởng B. Bộ thử không chứng minh IAM, mã hóa hoặc an ninh dịch vụ cloud thật.

## 5. Lưu, xuất, xóa và kết thúc

Đề xuất log hoạt động tối đa 30 ngày, nếu hợp đồng đã rà soát không yêu cầu khác. Trung tâm được xuất JSON/CSV có schema, nguồn, thời gian và trạng thái cần thiết. Khi kết thúc: thu hồi khóa/quyền của dịch vụ, cung cấp cửa sổ xuất 30 ngày khi khả thi, xóa dữ liệu hoạt động theo thỏa thuận, backup hết hạn tối đa 30 ngày sau xóa; mọi ngoại lệ phải được ghi và thông báo.

Local test đã kiểm xuất/đọc lại 3 bản ghi, 9 trường, xóa logic database/snapshot và tombstone chặn restore. Xóa logic không phải secure erase. Bản đã xuất do khách kiểm soát và retention của Anthropic/cloud không tự biến mất khi startup xóa SQLite. Retention API có ngoại lệ, cần đối chiếu theo tài khoản thực và theo đường yêu cầu hỗ trợ phù hợp.

## 6. Sự cố, quyền chủ thể và trách nhiệm

Đơn vị vận hành phối hợp trung tâm khi nhận yêu cầu truy cập/sửa/xóa và khi phát hiện sự cố. Cô lập phần bị ảnh hưởng, thu hồi quyền khi cần, bảo toàn bằng chứng tối thiểu phù hợp và thông báo qua đầu mối hợp đồng theo thời hạn các bên thống nhất cùng quy định áp dụng. Không tự đặt một thời hạn pháp luật hoặc cam kết bồi thường chưa được bên có thẩm quyền rà soát.

Trung tâm chịu phê duyệt nguồn và quyền xử lý dữ liệu; đơn vị vận hành chịu lỗi sản phẩm trong phạm vi hợp đồng. Mức trách nhiệm, bồi thường, thời hạn thông báo, nơi giải quyết và điều kiện xóa phải được xác nhận trong văn bản có hiệu lực trước dữ liệu thật.

## 7. Nghiệm thu trước hiệu lực

Linh chuẩn bị trước 20/12/2026: xác nhận pháp nhân/người duyệt, tài khoản và DPA nhà cung cấp, cloud/region, retention/backup, bài thử trên hệ thống thật, đầu mối sự cố và quyền dữ liệu. Chỉ lưu bằng chứng đã có thật; không thêm chữ ký hoặc tên đại diện do AI tạo. Người mua và người có thẩm quyền quyết định chấp nhận. Cho tới lúc đó chỉ chạy dữ liệu tổng hợp.
