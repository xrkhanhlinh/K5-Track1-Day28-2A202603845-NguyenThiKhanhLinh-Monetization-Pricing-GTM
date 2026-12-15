<p align="center">
  <img alt="Python" src="https://img.shields.io/badge/python-3.9%2B-2e548a?style=flat-square">
  <img alt="Buổi" src="https://img.shields.io/badge/th%E1%BB%B1c%20h%C3%A0nh-120%20ph%C3%BAt-1a3355?style=flat-square">
  <img alt="Hình thức" src="https://img.shields.io/badge/l%C3%A0m%20c%C3%A1%20nh%C3%A2n-kh%C3%B4ng%20c%E1%BA%A7n%20code-2f8f5b?style=flat-square">
  <img alt="Track" src="https://img.shields.io/badge/AI20K-Track%201%20%C2%B7%20Day%2028-667085?style=flat-square">
</p>

<h3 align="center">Lab ngày 28 · Monetization One-Pager: từ chạy được đến bán được<br><em>Sản phẩm chạy rồi. Ai trả tiền, trả theo cái gì, gặp khách ở đâu, và vì sao họ tin? Một trang thôi.</em></h3>

---

> **Mọi con số trên trang phải trả lời được câu "vì sao là con số này, không phải con số khác?".** Số không có lý do là số ảo. Mỗi con số trên One-Pager truy được về một phép tính trong file Excel của bạn. Repo là Public: không đưa dữ liệu khách hàng thật hay thông tin cá nhân của người khác.

Sáng nay bạn nghe câu chuyện BIVA: sản phẩm chạy tốt, demo ai cũng khen, mà năm đầu không bán được. Chỉ sau khi trả lời đúng bốn câu hỏi, BIVA mới có người ký. Chiều nay, trong 120 phút, bạn viết **Monetization One-Pager** cho một sản phẩm AI: đúng bốn ô như trang của BIVA, mỗi con số có phép tính trong [`ngay-28/3-cost-price.xlsx`](ngay-28/3-cost-price.xlsx). Bạn đi qua **6 trạm**. Trạm 1–5, mỗi trạm làm ra một phần của trang; trạm 6 ráp lại.

**Hình thức: làm cá nhân.** Mỗi người một repo, tự làm, tự nộp link. Không cần code: cần Excel hoặc Google Sheets, và một công cụ chat AI (ChatGPT, Claude hoặc Gemini, bản miễn phí là đủ) để **phản biện** bài của bạn. Dùng AI thoải mái, miễn là khai trong AI log. Python 3.9+ (không cài thêm thư viện) chỉ dùng để **in tóm tắt số** và **tự kiểm trước khi nộp**. [Xem các chặng và điểm tự kiểm](CHECKPOINTS.md).

**Sau buổi học bạn làm được:**
- xác định ai trả tiền: túi tiền, người duyệt chi, phạm vi việc sản phẩm nhận, và một "job" khách coi là giá trị, đếm được tự động;
- chọn value metric bằng Attribution × Autonomy, đối chiếu với sản phẩm thật đang bán;
- tính chi phí mỗi job đủ 4 lớp (API, hạ tầng, HITL, retry), chia cho job **hoàn thành**, rồi ra giá sàn, giá trần, giá bán, biên lãi gộp và ngưỡng sống còn;
- chọn đúng một kênh từ pain moment và phép tính ngân sách CAC, nhận ra vùng chết, lập kế hoạch 90 ngày;
- dựng bộ bằng chứng trả lời người duyệt mua khi bạn không có mặt;
- ráp một trang mà người lạ đọc 2 phút là hiểu, và dùng AI để phản biện có kiểm chứng.

## Trước buổi học

1. Tạo repo của bạn theo [hướng dẫn nộp bài](SUBMISSION.md), clone về máy rồi chạy:

```bash
python3 check_setup.py
```

Khi thấy `Sẵn sàng`, máy đã đọc được file Excel và chạy được script.

Trên Windows, chạy trong PowerShell và bật UTF-8 để script in được tiếng Việt; nếu máy dùng lệnh `python`, thay `py` bằng `python`.

```powershell
$env:PYTHONUTF8 = "1"
py check_setup.py
```

Không cài Git hay Python? Bạn vẫn làm được bài chỉ bằng trình duyệt: xem [lối chỉ dùng trình duyệt](SUBMISSION.md#lối-chỉ-dùng-trình-duyệt-không-cài-gì). Khi đó bạn tự soát các ô tự kiểm (xanh lá) trong file và 9 câu cuối [RUBRIC](RUBRIC.md#tự-soi-trước-khi-nộp).

2. Đọc [đề bài, thuật ngữ, cách dùng file Excel](docs/01-overview.md) và [ba bài để chọn](docs/02-ba-bai.md).
3. Mở một cửa sổ chat AI, đặt tên **Chat Phản biện**. Bạn làm trước, rồi dán vào cho nó soi. Prompt mẫu giữ tiếng Anh để không lệch nghĩa.

## Lịch buổi học (120 phút)

```mermaid
flowchart LR
    B0["0:00 Bước 0<br/>chọn bài"] --> T1["0:10 Trạm 1<br/>ai trả tiền"]
    T1 --> T2["0:25 Trạm 2<br/>đếm cái gì"]
    T2 --> T3["0:40 Trạm 3<br/>chi phí và giá"]
    T3 --> T4["1:10 Trạm 4<br/>gặp khách ở đâu"]
    T4 --> T5["1:30 Trạm 5<br/>vì sao họ tin"]
    T5 --> T6["1:45 Trạm 6<br/>ráp One-Pager"]
```

| Giờ | Phần | Bạn làm ra |
|---|---|---|
| 0:00–0:10 | Mở đầu · [Bước 0 · Chọn bài](docs/02-ba-bai.md) | README mục 1: bài đã chọn |
| 0:10–0:25 | [Trạm 1 · Ai trả tiền](docs/03-tram-1-ai-tra-tien.md) | [`ngay-28/1-who-pays.md`](ngay-28/1-who-pays.md) · ô 1 |
| 0:25–0:40 | [Trạm 2 · Đếm cái gì](docs/04-tram-2-dem-cai-gi.md) | [`ngay-28/2-value-metric.md`](ngay-28/2-value-metric.md) · ô 2 |
| 0:40–1:10 | [Trạm 3 · Chi phí và giá](docs/05-tram-3-chi-phi-va-gia.md) (trạm nặng nhất) | Tab `cost`, `price`; [`ngay-28/3-cost-price.md`](ngay-28/3-cost-price.md) · ô 2, phần số |
| 1:10–1:30 | [Trạm 4 · Gặp khách ở đâu](docs/06-tram-4-gap-khach-o-dau.md) | Tab `channel`; [`ngay-28/4-channel.md`](ngay-28/4-channel.md) · ô 3 |
| 1:30–1:45 | [Trạm 5 · Vì sao họ tin](docs/07-tram-5-vi-sao-ho-tin.md) | [`ngay-28/5-trust.md`](ngay-28/5-trust.md) · ô 4 |
| 1:45–2:00 | [Trạm 6 · Ráp One-Pager, test người lạ, nộp](docs/08-tram-6-one-pager-va-nop.md) | [`ngay-28/ONE-PAGER.md`](ngay-28/ONE-PAGER.md); README mục 1–2; [`AI_SUPPORT_LOG.md`](ngay-28/AI_SUPPORT_LOG.md) |
| Trước 23:59 cùng ngày học | Hoàn thiện, tự kiểm, nộp | Link repo trên LMS |

**Bản rút gọn 90 phút** (chỉ khi giảng viên báo): Bước 0 5 phút, Trạm 1 10 phút, Trạm 2 10 phút, Trạm 3 25 phút, Trạm 4 15 phút, Trạm 5 13 phút, Trạm 6 12 phút. Bắt buộc chọn bài A hoặc B; Trạm 2 chỉ cần 1 sản phẩm so sánh; Trạm 4 bỏ prompt; Trạm 5 chỉ cần ba câu trả lời và bảng bộ bằng chứng. **Không bỏ** phép chia cho job hoàn thành và **không bỏ** ngưỡng sống còn. Tự kiểm bằng `python3 scripts/kiem_nop_bai.py --ban-90-phut`.

## Thứ tự cần giữ

1. **Mọi con số có lý do.** Số của đề ghi "Đề bài A"; số tự đặt ghi "Giả định: … vì …"; giá API của sản phẩm riêng ghi tên mô hình và **ngày kiểm tra**.
2. **Mọi phép tính làm trong file Excel.** Ô **vàng** là đầu vào. Ô **xanh dương** là chỗ **bạn tự viết công thức**: không bấm máy tính rồi chép tay. Ô **xanh lá** là ô tự kiểm, đã có công thức, đừng gõ đè.
3. **Chia cho job hoàn thành**, không phải job thử.
4. **Retry và HITL không bằng 0** khi không có lý do.
5. **Đúng một kênh** cho 90 ngày đầu.
6. **Số trên trang khớp Sheet.** Lưu file Excel bằng phần mềm bảng tính rồi mới chạy script: script đọc số đã tính lúc lưu, nó không tự tính lại.
7. **AI phản biện, bạn quyết.** AI hay bịa giá và tính sai: đối chiếu lại bằng công thức, ghi vào AI log cả lần chấp nhận lẫn lần từ chối.

## Cấu trúc repo

| Thư mục, file | Dùng để |
|---|---|
| [`README.md`](README.md) | **Mục 1–2** của bài nộp: thông tin người nộp, 3 dòng trả lời nhà đầu tư, test người lạ |
| [`ngay-28/`](ngay-28/) | Bài làm: file Excel, 6 file `.md` của 6 trạm, AI log |
| [`docs/`](docs/) | Đề bài, ba bài để chọn, hướng dẫn từng trạm |
| [`scripts/`](scripts/) | `tom_tat.py` in các số chính trong file Excel; `kiem_nop_bai.py` tự kiểm trước khi nộp |
| [RUBRIC.md](RUBRIC.md) · [SUBMISSION.md](SUBMISSION.md) · [CHECKPOINTS.md](CHECKPOINTS.md) | Thang điểm · cách nộp · điểm tự kiểm từng chặng |

## 1. Thông tin người nộp

- Họ và tên: Nguyễn Thị Khánh Linh
- Mã học viên: 2A202603845
- Lớp: K5 · Track 1
- Bài đã chọn: A · Trợ lý tư vấn buổi tối — Ca Tối AI
- Link Google Sheet (quyền xem): Không dùng Google Sheets. Bài tính trong [3-cost-price.xlsx](ngay-28/3-cost-price.xlsx).

**Ba dòng trả lời nhà đầu tư**:

- Dòng 1 · Ai trả tiền, trả theo cái gì: Giám đốc trung tâm duyệt từ ngân sách nhân sự tư vấn, trả 6.000đ cho một hội thoại AI hoàn thành sau đối soát; ở 2.100 job/tháng, hóa đơn là 12,6 triệu đồng theo tình huống đề A.
- Dòng 2 · Mỗi đơn vị có lãi không: Tổng COGS 3.823.392đ chia 2.100 job ra 1.820,66đ/job, bán 6.000đ có biên gộp 69,66%; containment giữ biên 60% là 53,10%, còn giữ sàn 3× cần 63,72%.
- Dòng 3 · Gặp khách ở đâu, vì sao họ tin: Founder bán trực tiếp khi giám đốc nhìn hàng chờ Zalo OA/fanpage buổi tối; CAC 25 triệu so ngân sách 105,32 triệu, kèm mô hình kinh tế và bản nháp kiểm soát rủi ro, còn eval, DPA và thử xuất/xóa phải hoàn tất trước pilot.

| Phần | Ở đâu |
|---|---|
| Trạm 1 | [1-who-pays.md](ngay-28/1-who-pays.md) |
| Trạm 2 | [2-value-metric.md](ngay-28/2-value-metric.md) |
| Trạm 3 | [3-cost-price.md](ngay-28/3-cost-price.md), [bảng tính](ngay-28/3-cost-price.xlsx) |
| Trạm 4 | [4-channel.md](ngay-28/4-channel.md) |
| Trạm 5 | [5-trust.md](ngay-28/5-trust.md), [hồ sơ pilot đề xuất](ngay-28/EVIDENCE_PACK.md) |
| Trạm 6 | [ONE-PAGER.md](ngay-28/ONE-PAGER.md) |
| Bản một trang để xem/in | [ONE-PAGER.pdf](ngay-28/ONE-PAGER.pdf) — xuất từ cùng nội dung Markdown, đã kiểm tra vừa một trang A4 |
| Nhật ký AI | [AI_SUPPORT_LOG.md](ngay-28/AI_SUPPORT_LOG.md) |

**Tính chất số liệu:** Số kinh tế là tình huống giả định đề A; mục tiêu 90 ngày và chính sách pilot là đề xuất có lý do, chưa có khách thật hoặc kết quả triển khai. Giá hai sản phẩm so sánh đã được mở kiểm tra tại nguồn chính thức ngày 15/12/2026. Outcome chỉ là giả thuyết định giá có điều kiện, phải có eval và đối soát trước thu tiền thật.

## 2. Test người lạ

Đưa [ONE-PAGER](ngay-28/ONE-PAGER.md) cho một người khác đọc 2 phút. Người đọc cần nói được: bán gì/cho ai/đơn vị tính tiền; mỗi đơn vị có lãi không và số chứng minh; gặp khách ở đâu và vì sao kênh đó. Không hỏi lại quá 3 câu.

- Người đọc: Bạn cùng lớp, theo xác nhận của học viên trong phiên làm việc ngày 15/12/2026.
- Trả lời được 3 câu mà không hỏi lại quá 3 câu: Có — học viên xác nhận “bạn cùng lớp đều cho kết quả tốt”. Chưa có số lượng câu hỏi lại cụ thể được cung cấp; không tự bổ sung lời nhận xét của người đọc.

| Câu bạn đọc hỏi lại | Bạn đã sửa gì trên ONE-PAGER |
|---|---|
| Không có câu hỏi cụ thể được cung cấp trong phản hồi “đều cho kết quả tốt”. | Giữ nội dung sau phản hồi tốt. Những sửa đã làm trước test: phân biệt cả tháng/ngoài giờ, ghi rõ số giả định, tách ngưỡng biên và sàn 3×. Không ghi các sửa này thành yêu cầu của người đọc. |

Kết quả được ghi theo báo cáo của học viên, AI không quan sát trực tiếp buổi đọc. Khi có câu hỏi cụ thể hoặc số câu hỏi lại, cập nhật nguyên ý và ghi sửa tương ứng; không tự tạo phản hồi để điền bảng.

**Đã tự rà soát bằng AI, chưa phải test người lạ:** Làm rõ số 3.000 là cả tháng, ghi 70% là giả định, tách ngưỡng biên 60% khỏi sàn 3× và ghi vốn trả CAC trước. Các sửa này đã có trong One-Pager.

**Trước nộp:** Test đã được học viên báo kết quả tốt; đọc lại các giả định, chạy `py scripts/tom_tat.py` và `py scripts/kiem_nop_bai.py`, rồi commit/push lên `main` và nộp link repo trên LMS. Không có xác nhận đã nộp LMS trong bản này.

**Kiểm chứng ngày 15/12/2026:** Bộ kiểm của lớp báo 0 lỗi, 0 cảnh báo. Đã tính lại bằng Microsoft Excel 16.0, thử containment 50%, biến thể HITL B, QA bằng 0, đầu vào thiếu và ngưỡng biên 60%, sau đó khôi phục đầu vào, lưu và mở lại file để kiểm tra. Công thức tự kiểm gốc, khóa bảo vệ và ba tab được giữ nguyên. Kết quả kiểm hình thức không thay thế việc giảng viên đánh giá lập luận hoặc bằng chứng thực tế.
