# Bằng chứng bổ sung của Ca Tối AI

Ngày bàn giao 15/12/2026. Người phụ trách: Nguyễn Thị Khánh Linh. Tất cả input, log và bản ghi trong thư mục này là dữ liệu tổng hợp; không có dữ liệu phụ huynh hoặc khách thật.

| Tài sản | Đã làm được gì | Phạm vi cần giữ đúng |
|---|---|---|
| [EVAL_REPORT.md](EVAL_REPORT.md) | Chạy 30 ca cố định qua bộ quy tắc tham chiếu, chấm hành vi/facts/critical; kiểm grader bằng 4 output sai | Không gọi Claude, không đo accuracy LLM hay người dùng thật |
| [eval_cases.jsonl](eval_cases.jsonl), [eval_results.jsonl](eval_results.jsonl), [run_manifest.json](run_manifest.json) | Có input/gold/output, phiên bản, hash và thời điểm chạy | Nhãn do AI soạn, chưa được người chấm độc lập xác nhận |
| [ledger_test_results.json](ledger_test_results.json) | Thử Usage/job, tenant, trùng, spam/demo, timeout và ca mở lại/chuyển người muộn | Không xác nhận adapter OA/fanpage hoặc lịch thật đã hoạt động |
| [OPERATING_DASHBOARD.xlsx](OPERATING_DASHBOARD.xlsx) | 8 chỉ số có công thức, nguồn và hành động; có tab Sources để cập nhật | Snapshot local + tài chính đề A; trường production/cohort trống hiển thị n.a. |
| [data_lifecycle_results.json](data_lifecycle_results.json) | 8 kiểm tra xuất/đọc lại, quyền, thu hồi, xóa logic/snapshot và restore bằng tombstone | SQLite tạm và snapshot local, không phải xóa vật lý/cloud hoặc receipt của Anthropic |
| [VENDOR_REVIEW.md](VENDOR_REVIEW.md) | Đã đối chiếu giá/cache, no-training, DPA và retention ở nguồn chính thức | Chưa mở/chấp nhận tài khoản, chưa có kiểm cấu hình hoặc cloud/region của dự án |
| [DATA_PROCESSING_DRAFT.md](DATA_PROCESSING_DRAFT.md) | Dự thảo vai trò, xử lý, quyền dữ liệu, lưu/xóa, rời dịch vụ và điều kiện nghiệm thu | Chưa ký, chưa có hiệu lực; không đổi nhãn thành hợp đồng đã chấp thuận |
| [PRIOR_WORK.md](PRIOR_WORK.md) | Nối bài Day 21–27 thật đã đọc | Các bài khác sản phẩm, chỉ tái dùng phương pháp |

## Chạy lại

```powershell
$env:PYTHONUTF8 = "1"
py scripts/run_evidence.py
py scripts/kiem_nop_bai.py
```

`run_evidence.py` chỉ dùng thư viện chuẩn, không gọi mạng, dùng API key hoặc ghi dữ liệu ra bên ngoài. Tệp SQLite nằm trong thư mục tạm riêng dưới `.work-day28`, được dọn sau test; receipt giữ số lượng và hash. Không xóa thư mục tùy ý.

Lệnh cập nhật JSON/JSONL, không tự ghi dashboard XLSX. Khi nguồn đổi: cập nhật các giá trị local ở Sources!C8:C12, số tài chính ở C13:C19, và số production có cùng kỳ ở C23:C26; Dashboard tự tính. Không thay ô trống bằng 0 khi chưa có dữ liệu. Lưu file rồi xuất lại nếu cần bản snapshot mới. Chủ trì Linh đối soát hàng tuần và trước pilot.

Các điều kiện production còn phụ thuộc tài khoản, hạ tầng, người mua và đánh giá độc lập đã được ghi người làm/deadline trong 5-trust.md. LMS đã được học viên báo nộp; thư mục này không tạo biên nhận giả của LMS hoặc nhà cung cấp.

## Kiểm tra bàn giao

Bộ kiểm bài của lớp: 0 lỗi, 0 cảnh báo; các công thức tự kiểm và bảo vệ sheet gốc được giữ nguyên. Excel đã được tính lại và thử với đầu vào thay đổi, dữ liệu thiếu, mẫu số 0 và giá không đủ bù biến phí; dashboard giữ các trường production chưa có dữ liệu ở `n.a.`. One-Pager PDF đã kiểm hiển thị đủ trên 1 trang. Các script kiểm bài gốc không bị sửa.
