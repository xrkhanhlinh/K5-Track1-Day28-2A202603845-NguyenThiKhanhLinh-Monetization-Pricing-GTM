# Kiểm tra bàn giao v2 · 15/12/2026

Phạm vi: bài làm Day 28, bảng kinh tế đề A và bộ tham chiếu chạy cục bộ trên dữ liệu tổng hợp. Không có lần gọi Claude hoặc vận hành với khách thật trong lần kiểm tra này.

| Kiểm tra | Kết quả đã quan sát |
|---|---|
| `py scripts/kiem_nop_bai.py` | 0 lỗi, 0 cảnh báo; One-Pager khoảng 429 chữ; 17 dòng AI log. Đây là kiểm hình thức của lớp. |
| Bộ tham chiếu | 30/30 ca khớp hành vi và dữ kiện mong đợi, 0 lỗi nghiêm trọng theo grader; 4 output cố tình sai đều bị từ chối. [Receipt và hash](run_manifest.json). |
| Đếm Usage/job | 30 Usage hợp lệ, 13 job hoàn thành; đã kiểm trùng, spam/demo, lỗi trước phản hồi, tách tenant, mở lại/chuyển người muộn và ranh giới trước/đúng/sau 24 giờ bằng đồng hồ giả lập. [Receipt](ledger_test_results.json). |
| Vòng đời dữ liệu | 8 kiểm tra đạt trên SQLite tạm và snapshot local, gồm JSON/CSV đọc lại, quyền, thu hồi, xóa logic và tombstone khi restore. [Receipt](data_lifecycle_results.json). |
| Excel kinh tế | Tính lại bằng Microsoft Excel 16.0; doanh thu 12.600.000đ, COGS 3.839.161,728đ, biên gộp 69,530462%; sửa đầu vào kiểm tra được phụ thuộc công thức. |
| Kịch bản Excel | Đã thử containment 50%, volume 1.000, đúng ngưỡng biên 60%, biến thể HITL B, QA bằng 0, giá không đủ biến phí và volume bỏ trống; sau đó khôi phục đầu vào đề A. |
| Dashboard | Công thức nhận thay đổi nguồn; 70/100 = 70%, 0/100 = 0%; mẫu số 0 hoặc thiếu dữ liệu hiện `n.a.`. Đã khôi phục các trường production để trống và lưu cache số. |
| Cấu trúc workbook | Đúng 3 tab `cost`, `price`, `channel`; giữ nguyên mọi công thức tự kiểm và bảo vệ sheet của mẫu. Dashboard có 2 tab `Dashboard`, `Sources`. Không phát hiện lỗi cache/cấu trúc XML hay công thức trong vùng đã kiểm. |
| Trình bày | Đã xem ảnh render Excel và hai PDF; mỗi PDF 1 trang, chữ tiếng Việt và các số chính hiển thị đủ. Dashboard đã kiểm font, cỡ chữ, lề và vùng in. |
| Liên kết và nguồn | Liên kết Markdown nội bộ tồn tại; hash hai script và dataset khớp manifest; timestamp dashboard khớp lần chạy đã lưu. |

## Chạy lại phần độc lập với phần mềm bảng tính

```powershell
$env:PYTHONUTF8 = "1"
py scripts/run_evidence.py
py scripts/tom_tat.py
py scripts/kiem_nop_bai.py
```

Lệnh đầu cập nhật receipt JSON/JSONL; cập nhật lại Sources và xuất dashboard theo [hướng dẫn](README.md) nếu chạy lại. Hai script mới chỉ dùng thư viện chuẩn. Các script kiểm bài của lớp được giữ nguyên.

## Giới hạn nghiệm thu

Kết quả 30/30 là của bộ quy tắc tham chiếu và grader do AI xây, chưa phải đánh giá độc lập hoặc chất lượng Claude. Tài chính là kịch bản đề A có điều chỉnh prefix cache 4.096 token; không phải số vận hành. DPA là dự thảo, tài khoản/region/cloud và việc xóa tại provider chưa được xác nhận. Chủ trì và hạn hoàn tất trước pilot nằm trong [Trạm 5](../5-trust.md). LMS đã được học viên báo nộp; không có biên nhận LMS do AI xác minh.
