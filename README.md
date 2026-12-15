# Ca Tối AI · Bài nộp Day 28

## 1. Thông tin người nộp

- Họ và tên: Nguyễn Thị Khánh Linh
- Mã học viên: 2A202603845
- Lớp: K5 · Track 1
- Bài đã chọn: A · Trợ lý tư vấn buổi tối — Ca Tối AI
- Link Google Sheet (quyền xem): Không dùng Google Sheets. [Bảng tính](ngay-28/3-cost-price.xlsx).

**Ba dòng trả lời nhà đầu tư**:

- Dòng 1 · Ai trả tiền, trả theo cái gì: Giám đốc trung tâm duyệt ngân sách nhân sự tư vấn, trả Usage 4.200đ/cuộc hợp lệ, gồm chuyển người kèm ngữ cảnh, tối đa 3.000 cuộc/tháng tương đương 12,6 triệu đồng theo tình huống đề A.
- Dòng 2 · Mỗi đơn vị có lãi không: COGS 3.839.161,73đ, chi phí/job hoàn thành 1.828,17đ ở 2.100 job, biên gộp 69,53%; sàn Usage 3.839,16đ, ngưỡng giữ biên 60% là 1.499,48 cuộc/tháng.
- Dòng 3 · Gặp khách ở đâu, vì sao họ tin: Founder bán trực tiếp khi giám đốc thấy tin chờ trên OA/fanpage; CAC đề 25 triệu so ngân sách 105.130.059,26đ, kèm eval tham chiếu, dashboard, kiểm xuất/xóa local và nguồn chính sách nhà cung cấp.

| Phần | Ở đâu |
|---|---|
| Trạm 1–2 | [Ai trả tiền](ngay-28/1-who-pays.md), [Value metric](ngay-28/2-value-metric.md) |
| Trạm 3–4 | [Chi phí/giá](ngay-28/3-cost-price.md), [Excel](ngay-28/3-cost-price.xlsx), [kênh](ngay-28/4-channel.md) |
| Trạm 5 | [Trust](ngay-28/5-trust.md), [hồ sơ bằng chứng](ngay-28/EVIDENCE_PACK.md) |
| Trạm 6 | [One-Pager](ngay-28/ONE-PAGER.md), [PDF một trang](ngay-28/ONE-PAGER.pdf) |
| Bằng chứng chạy bổ sung | [Mục lục và phạm vi](ngay-28/evidence/README.md), [eval](ngay-28/evidence/EVAL_REPORT.md), [dashboard](ngay-28/evidence/OPERATING_DASHBOARD.xlsx) |
| Nhà cung cấp và dữ liệu | [Thẩm định](ngay-28/evidence/VENDOR_REVIEW.md), [dự thảo DPA](ngay-28/evidence/DATA_PROCESSING_DRAFT.md), [receipt xuất/xóa local](ngay-28/evidence/data_lifecycle_results.json) |
| Nhật ký AI | [AI_SUPPORT_LOG.md](ngay-28/AI_SUPPORT_LOG.md) |

**Phạm vi:** Tài chính theo đề A, có giả định cache 4.096 token. Kiểm thử dùng dữ liệu tổng hợp và bộ quy tắc local; chưa đo chất lượng Claude. DPA là dự thảo, chưa có hiệu lực.

## 2. Test người lạ

- Người đọc: Bạn cùng lớp, theo xác nhận của học viên ngày 15/12/2026.
- Trả lời được 3 câu mà không hỏi lại quá 3 câu: Theo xác nhận “bạn cùng lớp đều cho kết quả tốt”; chưa có số lượng câu hỏi lại cụ thể được cung cấp.

| Câu bạn đọc hỏi lại | Bạn đã sửa gì trên ONE-PAGER |
|---|---|
| Học viên báo kết quả tốt, không cung cấp câu hỏi cụ thể. | Sau tự rà soát, làm rõ Usage tính cả ca chuyển người, phân biệt biên gộp với lãi ròng và ghi phạm vi kiểm thử local. Đây là chỉnh sửa của tác giả, không gán thành góp ý của người đọc. |

## 3. Kiểm tra và nộp bài

```powershell
$env:PYTHONUTF8 = "1"
py scripts/tom_tat.py
py scripts/kiem_nop_bai.py
```

- Bộ kiểm của lớp: 0 lỗi, 0 cảnh báo. One-Pager có 4 ô, khoảng 429 chữ; các số được đối chiếu với Excel.
- Bằng chứng local: 30 ca tham chiếu, 4 output sai kiểm bộ chấm, 8 kiểm tra dữ liệu; xem [nguồn và cách chạy lại](ngay-28/evidence/README.md).
- LMS: học viên xác nhận đã nộp link ngày 15/12/2026. Bản cập nhật được đẩy vào cùng repo, nhánh `main`.
- [Yêu cầu nộp bài](SUBMISSION.md) · [Thang điểm](RUBRIC.md) · [Đề và hướng dẫn](docs/01-overview.md).
