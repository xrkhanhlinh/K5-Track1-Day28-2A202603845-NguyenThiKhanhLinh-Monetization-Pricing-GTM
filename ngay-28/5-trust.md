# Trạm 5 · Vì sao họ tin (ô 4)

Hồ sơ đã có tài sản local chạy được và phần xác minh tài liệu nhà cung cấp. Phạm vi bằng chứng được tách rõ trong [evidence/README.md](evidence/README.md); chưa có khách/LLM production hoặc chữ ký hợp đồng.

## Ba câu người duyệt mua luôn hỏi

### 1. AI có bịa không, nói sai với khách thì sao?

AI có thể sai. Bộ tham chiếu local có 30 ca tổng hợp, 30 ca khớp quy tắc và 0 lỗi nghiêm trọng được grader phát hiện; bốn output cố ý sai cũng bị loại. Đây là kiểm bộ quy tắc và bộ chấm, chưa là accuracy của Claude. 70% containment trong Excel vẫn là số giả định của đề A; 13/30 ca local tự xong không thay thế số đó vì bộ test tập trung ngoại lệ.

Đặc tả yêu cầu nguồn học phí/lịch có phiên bản; thiếu/hết hạn thì chuyển người, không tự hứa giảm phí hay đầu ra. Startup chịu QA 5% và mọi khiếu nại; trung tâm duyệt nguồn, giữ người nhận ca khó. Sai học phí, lịch hoặc lộ dữ liệu dẫn tới dừng nhóm nội dung, cô lập lỗi, điều chỉnh hóa đơn và kiểm lại trước mở. Quy tắc đếm đã thử với ca trùng, handoff/reopen muộn và cửa sổ 24 giờ. Trước pilot phải chạy chính bộ ca này với output LLM thực và rà độc lập, không mở tự động chỉ từ kết quả local.

### 2. Dữ liệu có bị dùng để huấn luyện mô hình không?

Nhà cung cấp tham chiếu kỹ thuật được chọn là Claude Haiku 4.5 qua API thương mại trực tiếp. Theo [chính sách commercial](https://privacy.claude.com/en/articles/7996868-is-my-data-used-for-model-training), input/output mặc định không dùng huấn luyện; feedback hoặc đồng ý khác có thể làm thay đổi cách dùng dữ liệu. [DPA](https://privacy.claude.com/en/articles/7996862-how-do-i-view-and-sign-your-data-processing-addendum-dpa) được tích hợp khi chấp nhận Commercial Terms. [Retention API](https://privacy.claude.com/en/articles/7996866-how-long-do-you-store-my-organization-s-data) thông thường là xóa trong 30 ngày, có ngoại lệ tính năng, thỏa thuận, chính sách/law. Không đồng nghĩa zero retention.

Đã có [bảng thẩm định](evidence/VENDOR_REVIEW.md) và [phụ lục xử lý dữ liệu dự thảo](evidence/DATA_PROCESSING_DRAFT.md), gồm vai trò, phạm vi dữ liệu, giảm định danh, quyền xuất/xóa và việc phải xác nhận. Chưa mở/chấp nhận tài khoản thương mại hay kiểm cấu hình thực, chưa chọn cloud/region, nên không nhận DPA của dự án đã có hiệu lực. Demo không gọi mạng và không đưa dữ liệu thật tới API. Không dùng feedback chứa dữ liệu khách. Linh chốt tài khoản, DPA và nơi lưu trước 20/12/2026, trước pilot thật.

### 3. Công ty bạn ngừng hoạt động thì dữ liệu ở đâu, lấy lại thế nào?

Trung tâm giữ tài khoản OA/fanpage và nguồn gốc. Bài thử local đã xuất 3 bản ghi tổng hợp sang CSV/JSON, đọc lại đủ trường, chặn truy cập khác tenant, thu hồi quyền, xóa logic dữ liệu A khỏi SQLite/snapshot và giữ dữ liệu B; bài thử restore dùng tombstone để không phục hồi A. Xem [data_lifecycle_results.json](evidence/data_lifecycle_results.json). Có tám kiểm tra đạt, không phải chứng nhận xóa vật lý trên cloud/provider.

Bản xuất trước xóa là bản khách giữ, không tự biến mất khi xóa dữ liệu phía dịch vụ; receipt nêu rõ điều này. Đề xuất cửa sổ xuất 30 ngày khi ngừng dịch vụ, backup hết hạn tối đa 30 ngày sau yêu cầu, với ngoại lệ phải thống nhất hợp đồng. Trước dùng dữ liệu thật cần kiểm tương tự trên hạ tầng, backup và API đã chọn, ghi người chịu trách nhiệm và receipt thực. Không hứa xóa nhà cung cấp ngay lập tức khi chỉ xóa database của startup.

## Bộ bằng chứng

| Tài sản | Trả lời câu gì | Nguồn trong khóa | Trạng thái | Nội dung cụ thể, hoặc người làm + deadline |
|---|---|---|---|---|
| Báo cáo eval | Đúng bao nhiêu %, ca nào chuyển người | Day 21 | Đã có | evidence/EVAL_REPORT.md, 30 input/output và manifest có hash; 30/30 quy tắc khớp, 0 critical, 4 bad controls bị loại. Là reference-rule local, không phải eval LLM. Linh bổ sung chạy LLM và chấm độc lập trước 18/12/2026. |
| Rủi ro và trách nhiệm | Ai chịu khi sai, quyền dừng ở đâu | Day 22 | Đã có | EVIDENCE_PACK.md có phân công rủi ro; DATA_PROCESSING_DRAFT.md và VENDOR_REVIEW.md có điều kiện dữ liệu và nguồn. Chưa có chữ ký; Linh xác nhận với bên mua trước 19/12/2026. |
| Chuỗi cổng, luật dừng | Sai thì rút lại thế nào | Day 23 | Đã có | EVIDENCE_PACK.md mục 3, các ca nguồn hết hạn, tool lỗi, injection và kiểm quyền/restore đã thử local. Chưa diễn tập trên OA/cloud; Linh hoàn tất trước 20/12/2026. |
| Kinh tế đơn vị | Bạn có sống đủ lâu để phục vụ tôi không | Day 24, Trạm 3 hôm nay | Đã có | 3-cost-price.xlsx có Usage 4.200đ, điều chỉnh cache 4.096, bốn lớp chi phí, biên 69,53%, ngưỡng volume và stress test. Chưa chứng minh runway/lợi nhuận ròng. |
| Operating dashboard | Bạn có biết mình đang tốt hay xấu không | Day 27 | Đã có | evidence/OPERATING_DASHBOARD.xlsx có 8 chỉ số, nguồn, hành động, công thức và trường production/cohort để trống có chủ đích. Bản snapshot local + số đề; Linh nối log thật trước 22/12/2026. |
| Báo cáo cho người giữ tiền | Họ thấy giá trị bằng ngôn ngữ của họ | Hôm nay | Đã có | Bảng dưới báo riêng 3.000 Usage bị tính phí và 2.100 job tự xong để người mua không nhầm cách tính tiền. Số mẫu của đề A, không phải hóa đơn thật. |

Các bài Day 21–27 thực tế đã được tìm và đối chiếu; chúng là sản phẩm khác. [PRIOR_WORK.md](evidence/PRIOR_WORK.md) liên kết rõ nguồn phương pháp, tránh mang kết quả của trợ lý đặt vé hoặc Keeply sang Ca Tối AI. Các tài sản local đã hoàn thiện; eval production, cloud và chữ ký là cổng triển khai ngoài repo, có người làm và deadline như trên.

## Báo cáo tháng gửi người giữ tiền

| Con số | Giá trị mẫu một tháng | Vì sao người giữ tiền quan tâm |
|---|---|---|
| Usage hợp lệ và hóa đơn | 3.000 cuộc ×4.200đ =12.600.000đ | Đối chiếu lượng dùng được tính tiền, gồm phiên chuyển người có ngữ cảnh; không phải 2.100 job outcome. price!B7, B6, B18. |
| Hội thoại AI tự hoàn thành | 2.100 trên 3.000 theo giả định 70% | Biết lượng việc tự xử lý; yêu cầu eval/QA trước coi là giá trị đã nhận. cost!B8 và B6. |
| Ca vẫn cần người | 900 ca, khoảng 90 giờ/tháng | Bố trí tư vấn viên, không bị hứa thay toàn bộ hai người. cost!H7 và H10. |
| Lịch học thử qua trợ lý | 180 lịch theo đề A | Đối chiếu lịch thật; không gọi là đăng ký tăng thêm do AI. price!H6. |

Trước gửi tháng thật phải thay số mẫu bằng dữ liệu đã đối soát cùng kỳ và ngoại lệ. Không dùng lãi startup thay cho giá trị người mua.
