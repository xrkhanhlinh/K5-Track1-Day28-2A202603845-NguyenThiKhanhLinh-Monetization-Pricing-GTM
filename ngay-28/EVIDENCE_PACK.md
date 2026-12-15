# Ca Tối AI: hồ sơ bằng chứng và cổng triển khai

Ngày cập nhật 15/12/2026. Chủ trì: Nguyễn Thị Khánh Linh. Phạm vi đã chạy: bộ quy tắc và quy trình local, dùng dữ liệu tổng hợp. Giá trị tài chính là tình huống đề A có điều chỉnh cache; không có dữ liệu khách thật hoặc chữ ký nhà cung cấp.

## 1. Đối soát Usage và job hoàn thành

Usage tính một lần theo `(tenant_id, conversation_id)` khi phiên hợp lệ đã được phản hồi hoặc chuyển người kèm ngữ cảnh. Không đếm API call, spam, demo, trùng và lỗi trước phản hồi. Job hoàn thành yêu cầu AI xử lý đủ theo nguồn được duyệt, không handoff hoặc reopen cùng vấn đề, đủ cửa sổ 24 giờ và qua QA. Job hoàn thành dùng phân tích chất lượng/chi phí, không là đơn vị hóa đơn hiện tại.

Bộ đếm đã thử 30 phiên local; 13 job hoàn thành, 30 Usage. Mutation kiểm phiên trùng, spam/demo, pre-response timeout, khóa tenant, handoff/reopen muộn, cửa sổ chưa đủ. Xem `evidence/ledger_test_results.json`. Các bản ghi là snapshot theo thứ tự thời gian; cờ handoff/reopen không được xóa bởi snapshot sau.

## 2. Rủi ro và trách nhiệm

| Rủi ro | Startup chịu phần việc | Trung tâm chịu phần việc | Bằng chứng/cổng |
|---|---|---|---|
| Sai học phí/lịch | Quản lý truy xuất và phiên bản, QA, sửa lỗi sản phẩm, điều chỉnh hóa đơn | Duyệt và cập nhật nguồn trước sử dụng | Eval nguồn hết hạn/lỗi lịch đã chạy local; phải kiểm LLM và dữ liệu thật trước tự động. |
| Khách bị bỏ ở ca chuyển | Lưu ngữ cảnh, phát handoff và theo dõi | Bố trí người trực và xác nhận SLA khả thi | Có rule chuyển và log local; chưa kiểm adapter OA hoặc trực ca. |
| Tính tiền nhầm | Ledger duy nhất theo tenant/phiên, loại ngoại lệ, xuất đối soát | Kiểm Usage tính cả ca chuyển và khiếu nại trong cửa sổ thỏa thuận | Ledger mutation tests; không tự đổi metric sau khi khách đã mua. |
| Lộ dữ liệu | Giảm định danh, phân quyền, điều tra và thông báo theo hợp đồng | Duyệt dữ liệu nguồn, quyền sử dụng và yêu cầu chủ thể dữ liệu | DATA_PROCESSING_DRAFT.md, VENDOR_REVIEW.md và local lifecycle receipt; chưa có DPA dự án có hiệu lực. |
| Dịch vụ ngừng | Cung cấp xuất và quy trình rời dịch vụ | Giữ quyền OA/fanpage và bản xuất | 8 kiểm tra lifecycle local, chưa phải xóa vật lý/cloud/provider. |

Không nhận đã có giới hạn bồi thường hay phân chia trách nhiệm được bên mua chấp thuận. Linh xác nhận trước 19/12/2026.

## 3. Cổng, dừng và mở lại

1. Trước pilot dữ liệu thật: duyệt nguồn, điều kiện tính Usage và quota; eval LLM trên bộ ca giữ riêng và rà độc lập; chốt tài khoản thương mại/DPA, cloud/region, phân quyền; thử xuất/xóa trên hệ thống đã chọn. Chưa đủ thì chỉ thử dữ liệu tổng hợp.
2. Theo phiên: thiếu/hết hạn nguồn, lịch lỗi, khách muốn người hoặc ngoài phạm vi thì chuyển người. Không lấy confidence chưa hiệu chuẩn làm bằng chứng đúng.
3. Dừng nhóm nội dung ngay khi phát hiện sai học phí, xác nhận lịch không tồn tại hoặc lộ thông tin. Không cô lập được thì tắt tự động toàn trung tâm, giữ luồng người.
4. Mở lại sau sửa nguồn/cấu hình, chạy lại ca lỗi và ca giữ riêng, kiểm log và được người phụ trách trung tâm đồng ý. Giữ phiên bản để rollback.
5. Cổng kinh tế Usage: nhận khách dự kiến từ 2.500 cuộc/tháng, quota 3.000; theo dõi biên ≥60%, chi phí/cuộc và cache hit. Nếu giá không đủ bù biến phí theo mục tiêu, tăng volume không cứu được mô hình.

Các rule an toàn đã diễn tập trong môi trường tham chiếu local. Không suy thành đã triển khai cloud/OA hoặc được người mua duyệt. Linh chốt cổng triển khai trước 20/12/2026.

## 4. Dữ liệu và rời dịch vụ

Đã có thẩm định chính sách API thương mại Anthropic và dự thảo xử lý dữ liệu của Ca Tối AI. API mặc định no-training theo nguồn chính thức có các ngoại lệ được nêu; DPA của Anthropic tích hợp khi chấp nhận Commercial Terms. Chưa có tài khoản/hợp đồng dự án được chấp nhận, cloud/region chưa chọn. Không tự nhận zero retention hoặc dữ liệu chỉ ở Việt Nam.

Bài thử local tạo SQLite và snapshot tổng hợp trong thư mục tạm, xuất CSV/JSON, đọc lại, chặn sai tenant, thu hồi quyền, xóa logic và lọc snapshot restore bằng tombstone. Dữ liệu tenant B giữ nguyên. Bản đã xuất do khách giữ được ghi riêng, không bị gọi là đã xóa. Không chứng minh xóa vật lý ổ đĩa hoặc xác nhận Anthropic/cloud đã xóa dữ liệu.

Xem [kiểm dữ liệu](evidence/data_lifecycle_results.json), [dự thảo DPA](evidence/DATA_PROCESSING_DRAFT.md) và [thẩm định](evidence/VENDOR_REVIEW.md). Trước production, lặp lại trên dịch vụ và backup thật, chốt retention và receipt, Linh phụ trách trước 20/12/2026.

## 5. Eval và dashboard

Đã có `evidence/EVAL_REPORT.md`, 30 ca input/gold/output, bốn negative controls, manifest/hash và mã chạy `py scripts/run_evidence.py`. Tỷ lệ 30/30 đo khớp quy tắc local; chưa là kết quả Claude. Bộ ca nhiều ngoại lệ và nhãn do AI soạn, cần người rà độc lập trước áp dụng production. 70% containment trong tài chính vẫn là giả định đề, không thay bằng 13/30.

`evidence/OPERATING_DASHBOARD.xlsx` có tám chỉ số và nguồn. Những số local, số kế hoạch và production được đánh dấu khác nhau; production containment/retention thiếu dữ liệu hiển thị n.a. Source tab có trường nhập số thực. Dashboard là snapshot của run_manifest, cần xuất lại khi nguồn đổi. Không dùng điểm local để bật cổng mở rộng. Linh chạy LLM trước 18/12/2026, nối log thật trước 22/12/2026.

## 6. Liên kết và trạng thái bàn giao

- [Nguồn phương pháp Day 21–27](evidence/PRIOR_WORK.md): đã đối chiếu, khác sản phẩm.
- [Báo cáo eval](evidence/EVAL_REPORT.md), [sổ Usage](evidence/ledger_test_results.json), [kiểm dữ liệu](evidence/data_lifecycle_results.json).
- [Dashboard](evidence/OPERATING_DASHBOARD.xlsx), [thẩm định nhà cung cấp](evidence/VENDOR_REVIEW.md), [dự thảo DPA](evidence/DATA_PROCESSING_DRAFT.md).
- README ghi phản hồi test người lạ theo xác nhận của học viên. LMS đã nộp theo xác nhận của học viên; không có receipt LMS do AI kiểm trực tiếp.
