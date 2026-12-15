# Thẩm định nhà cung cấp tham chiếu

Ngày kiểm nguồn: 15/12/2026. Người phụ trách: Nguyễn Thị Khánh Linh. Lựa chọn kỹ thuật tham chiếu: Claude Haiku 4.5 qua API thương mại trực tiếp của Anthropic. Đây là lựa chọn để thiết kế/định giá, chưa mở tài khoản hoặc chấp nhận điều khoản thay mặt một pháp nhân.

## Nguồn và kết luận có giới hạn

| Chủ đề | Nguồn chính thức đã đọc | Kết luận dùng trong bài |
|---|---|---|
| Giá model | [Haiku 4.5 overview](https://platform.claude.com/docs/en/models/haiku-4-5/overview) | Giá tham chiếu USD/triệu token: input 1, output 5, ghi cache 5 phút 1,25, đọc 0,10. Không suy ra toàn bộ chi phí sản phẩm chỉ có token. |
| Điều kiện cache | [Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) | Haiku 4.5 cần prefix ít nhất 4.096 token; TTL 5 phút được làm mới khi đọc. Chỉnh mô hình đề từ 4.000/5.000 thành 4.096/5.096, cần xác nhận tokenizer và usage hit thực. |
| Huấn luyện dữ liệu | [Commercial training policy](https://privacy.claude.com/en/articles/7996868-is-my-data-used-for-model-training) | Input/output commercial mặc định không dùng huấn luyện. Feedback hoặc đồng ý khác có thể cho phép dùng. Không khẳng định tuyệt đối cho mọi sản phẩm/tài khoản. |
| DPA | [Cách chấp nhận DPA](https://privacy.claude.com/en/articles/7996862-how-do-i-view-and-sign-your-data-processing-addendum-dpa), [Commercial Terms](https://www.anthropic.com/legal/commercial-terms), [DPA](https://www.anthropic.com/legal/data-processing-addendum) | DPA được tích hợp khi khách chấp nhận Commercial Terms. Có tài liệu công khai không chứng minh tài khoản dự án đã chấp nhận hoặc có người đủ thẩm quyền. Dùng nền tảng thứ ba phải kiểm điều khoản riêng. |
| Retention | [Organization data retention](https://privacy.claude.com/en/articles/7996866-how-long-do-you-store-my-organization-s-data) | API thông thường xóa trong 30 ngày; có ngoại lệ cho tính năng lưu lâu hơn, thỏa thuận riêng, chính sách sử dụng và pháp luật. Không coi no-training là zero retention hoặc hứa startup xóa được bản của provider ngay. |

Không sao chép chính sách consumer sang API thương mại. Chưa xác minh vị trí xử lý thực, nhà xử lý phụ áp dụng cho tài khoản hoặc phương án cloud của startup. Không nhận có chứng nhận/an ninh chỉ từ việc nhà cung cấp có Trust Center.

## Điều kiện triển khai và người phụ trách

| Hạng mục còn cần bằng chứng | Người làm | Deadline | Bằng chứng nghiệm thu |
|---|---|---|---|
| Tài khoản API thương mại đúng chủ thể và quyền chấp nhận | Linh và người có thẩm quyền của đơn vị vận hành | 20/12/2026, trước dữ liệu thật | Biên bản chấp nhận/điều khoản của tài khoản, không công khai khóa hoặc định danh nhạy cảm |
| Nhà xử lý phụ, cloud/region, retention, đường yêu cầu xóa | Linh và người duyệt dữ liệu của trung tâm | 20/12/2026 | Data-flow áp dụng thật, danh sách bên xử lý, cấu hình/điều khoản đã đối chiếu |
| No-training và feedback áp dụng cho dự án | Linh | 20/12/2026 | Rà tài khoản/điều khoản, quy trình không gửi feedback chứa dữ liệu khách |
| Cache thực và chi phí | Linh | Trước pilot, muộn nhất 20/12/2026 | Usage token, cache_creation/read và hóa đơn mẫu từ endpoint thật |
| Quyền export/delete, backup và phục hồi | Linh | 20/12/2026 | Thử trên dịch vụ thật, receipt/nhật ký; local receipt chỉ là bước tiền kiểm |

Không gửi dữ liệu phụ huynh thật trước khi hoàn thành. Chưa có bằng chứng nhận các điều kiện này thay người có thẩm quyền; không tạo tài khoản, phát sinh phí hoặc giả chữ ký để ghi “đã ký”.
