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

**Phạm vi:** Số kinh tế là đề A có giả định điều chỉnh cache 4.096 token. Bộ test/ledger/dữ liệu đều tổng hợp và chạy local, không dùng dữ liệu khách thật. Không nhận 30/30 là độ chính xác Claude hoặc DPA dự thảo là hợp đồng đã có hiệu lực. Đơn vị thu tiền đã đổi thực chất từ Outcome bản đầu sang Usage.

## 2. Test người lạ

- Người đọc: Bạn cùng lớp, theo xác nhận của học viên ngày 15/12/2026.
- Trả lời được 3 câu mà không hỏi lại quá 3 câu: Có theo phản hồi “bạn cùng lớp đều cho kết quả tốt”; chưa có số lượng câu hỏi lại cụ thể được cung cấp. Không tự tạo lời nhận xét của người đọc.

| Câu bạn đọc hỏi lại | Bạn đã sửa gì trên ONE-PAGER |
|---|---|
| Học viên báo kết quả tốt, không cung cấp câu hỏi cụ thể. | Ghi đúng mức phản hồi đã nhận. Không gán các câu mô phỏng dưới đây cho bạn cùng lớp. Bản v2 được làm rõ đơn vị Usage và phạm vi bằng chứng sau tự rà soát. |

### Hỏi–đáp mô phỏng theo yêu cầu học viên

Học viên yêu cầu AI tự xây câu trả lời bổ sung. Ba câu sau dùng tự rà độ rõ, **không phải bản ghi buổi đọc thật**. Khi đổi từ Outcome sang Usage, nên đưa bản mới cho người đọc xem lại trước đánh giá thương mại.

| Câu hỏi tự rà soát | Câu trả lời dự kiến | Chỉnh sửa có trong bản v2 |
|---|---|---|
| Trả tiền cho cuộc tự xong hay mọi cuộc được xử lý? | Usage 4.200đ/cuộc hợp lệ có phản hồi/chuyển người kèm ngữ cảnh; không thu API call, trùng, spam, demo hoặc lỗi trước phản hồi. Job tự xong là chỉ số chất lượng khác. | Ghi ngay Value metric và so sàn/trần cùng đơn vị. |
| Biên gộp có chứng minh AI đúng và có lãi ròng chưa? | Chưa. 69,53% là biên kịch bản với chi phí đủ bốn lớp; chưa gồm CAC/chi phí chung/thuế, 70% containment là giả định, 30/30 local chỉ kiểm bộ quy tắc. | Ghi rõ chất lượng production chưa đo và phạm vi bằng chứng. |
| Dữ liệu đã chắc chắn không dùng huấn luyện và xóa được hết chưa? | Đã đối chiếu chính sách API thương mại, có dự thảo và thử xóa logic local; tài khoản, cloud, chữ ký và xác nhận xóa provider chưa được kiểm. | Tách bằng chứng đã chạy khỏi cổng triển khai còn phụ thuộc bên ngoài. |

## 3. Kiểm chứng và trạng thái nộp

- Chạy lại bằng thư viện chuẩn: `py scripts/run_evidence.py`, `py scripts/tom_tat.py`, `py scripts/kiem_nop_bai.py`.
- Dashboard có nguồn và trường production/cohort trống; xuất lại workbook khi số nguồn đổi. Các script kiểm của lớp được giữ nguyên.
- LMS: học viên xác nhận **“tôi nộp link rồi”** ngày 15/12/2026. AI không truy cập LMS hoặc tự tạo biên nhận. Các bổ sung tiếp tục đẩy vào cùng URL repo; nếu LMS chốt SHA tại lúc nộp, học viên cần cập nhật theo quy định lớp.
- Hợp đồng/tài khoản có hiệu lực và dữ liệu production cần bên mua/nhà cung cấp xác nhận, không được tạo bằng cách đổi nhãn trong tài liệu.
