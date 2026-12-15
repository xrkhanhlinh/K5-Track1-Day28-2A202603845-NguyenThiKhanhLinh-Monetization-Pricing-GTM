# Trạm 3 · Chi phí và giá (ô 2, phần số)

Mô hình v2: đề A, Usage 4.200đ/cuộc hợp lệ, một trung tâm/tháng. Điều chỉnh minh bạch: cache từ 4.000 lên 4.096 token, tổng đầu vào từ 5.000 lên 5.096, do mức tối thiểu cache Haiku 4.5. 96 token bổ sung là giả định hướng dẫn ổn định, cần kiểm bằng tokenizer trước gọi thật; không tự nhận đã benchmark API.

## Sáu con số

| Con số | Giá trị | Ở đâu trong file |
|---|---|---|
| Chi phí mỗi job (chia cho job hoàn thành) | 1.828,17đ/job hoàn thành | cost, B40 |
| Giá sàn (3 ×) | 3.839,16đ/cuộc Usage; 5.484,52đ/job hoàn thành | price, B24 và B23 |
| Giá trần (cách bạn chọn) | 12.600.000đ/tháng, tương đương 4.200đ/cuộc ở 3.000 cuộc Usage | price, B29 và B30 |
| Giá bán đề xuất | 4.200đ/cuộc Usage hợp lệ | price, B6 |
| Biên lãi gộp | 69,53% trước CAC, chi phí quản lý và thuế | price, B21 |
| Ngưỡng sống còn | Sản lượng ≥1.499,48 cuộc/tháng, làm tròn lên 1.500 cuộc để biên ≥60% | price, B34 |
| Eval hiện tại | 3.000 cuộc/tháng theo đề A là giá trị hiện tại của biến volume; containment 70% vẫn là giả định, không phải kết quả eval LLM | price, B33 |

## Số đi kèm

| Con số | Giá trị | Ở đâu trong file |
|---|---|---|
| Chi phí AI một job, không cache (USD) | 0,0507680 USD | cost, B19 |
| Chi phí AI một job, có cache (USD) | 0,0259872 USD | cost, B20 |
| Cache tiết kiệm | 48,81% chi phí mô hình trước retry | cost, B21 |
| Tổng chi phí một tháng | 3.839.161,73đ | cost, B38 |
| Chi phí mỗi job thử | 1.279,72đ | cost, B39 |

**Token.** Không cache: `(8×5.096×1 + 8×250×5)/1.000.000 = 0,0507680 USD`. Có cache: `(4.096×1,25 + 7×4.096×0,10 + 8×1.000×1 + 8×250×5)/1.000.000 = 0,0259872 USD`. Giá [Haiku 4.5](https://platform.claude.com/docs/en/models/haiku-4-5/overview) được kiểm 15/12/2026. [Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) yêu cầu đủ 4.096 token và cache còn hiệu lực. Giả định bảy lượt đọc có cùng prefix và mỗi lần bắt đầu trong TTL 5 phút được làm mới; cần xác nhận bằng usage API. Không giả định cache hit chỉ vì có cờ cache.

| Lớp chi phí | Phép tính tháng | Thành tiền |
|---|---|---:|
| API | 3.000 × 675,67đ | 2.027.001,60đ |
| Retry | 8% × API | 162.160,13đ |
| Hạ tầng | Mức đề A | 1.200.000đ |
| HITL: QA | 3.000 × 5% × 3/60 × 60.000đ | 450.000đ |
| HITL: ca chuyển do startup chịu | A: trung tâm giữ người nhận ca khó | 0đ |
| Tổng | API + retry + hạ tầng + QA + phần chuyển của startup | 3.839.161,73đ |

Mẫu số chi phí/job là `3.000×70%=2.100` cuộc hoàn thành. Doanh thu Usage đếm **3.000 cuộc hợp lệ**, bao gồm chuyển người có ngữ cảnh. Hai mẫu số có ý nghĩa khác nhau và được ghi rõ trong hợp đồng. Chi phí/job thử thấp hơn chi phí/job hoàn thành 30%; giữ mẫu số hoàn thành khi phân tích hiệu quả AI.

## Biến thể HITL

- Chọn: A
- Lý do (một câu): Trung tâm giữ tư vấn viên nhận 900 ca khó, startup chịu QA nội bộ 450.000đ/tháng; không biến phần công của khách thành 0 hoặc hứa dịch vụ trọn gói.

900 ca ×6 phút là 90 giờ, tương đương 5.400.000đ công của khách. Nếu chuyển sang B, COGS thành 9.239.161,73đ, biên còn 26,67%. Không gộp B vào hợp đồng A ở cùng giá. QA vẫn là 150 cuộc và 7,5 giờ/tháng.

## Giá trần: chọn cách nào

- Lý do chọn: Theo nhân công, 50–70% của 18 triệu ra 9–12,6 triệu/tháng. Theo giá trị, 180 lịch ×30%×6 triệu =324 triệu doanh thu liên quan, lấy 10–25% ra 32,4–81 triệu. Hai trần trên chênh 68,4 triệu, gấp 6,43 lần. Chọn nhân công vì bảng lương dễ kiểm hơn attribution doanh thu, nhưng chưa khẳng định tiết kiệm đủ 18 triệu hoặc AI gây ra 324 triệu doanh thu.

Hành lang **cùng đơn vị Usage**: `3.839,16đ ≤ 4.200đ ≤ 4.200đ`. Không đem sàn 5.484,52đ/job hoàn thành so trực tiếp với giá/cuộc Usage. 3.000 cuộc cho doanh thu 12,6 triệu và lãi gộp 8.760.838,27đ; cần phỏng vấn xác nhận WTP vì giá ở đầu trên hành lang.

## Ngưỡng sống còn

- Một câu: Sản lượng tối thiểu giữ biên 60% là 1.499,48 cuộc/tháng, so với 3.000 cuộc của đề dư 1.500,52; giữ sàn 3× cần 2.306,45 cuộc, nên cổng nhận khách là 2.500 cuộc/tháng, không dùng ngưỡng containment cũ cho hợp đồng Usage.

Gọi `N` là số cuộc Usage/tháng, `v=879,720576đ/cuộc`, `F=1.200.000đ`, `p=4.200đ`. Ở A, `C(N)=vN+F`, `R(N)=pN`. Giải `1−C/R≥60%` cho `N≥F/(0,4p−v)=1.499,48`. Nếu `0,4p≤v` thì không có volume hữu hạn đạt mục tiêu. Để giữ sàn 3×, giải `N≥F/(p/3−v)=2.306,45`. Các phép tính nằm ở `price!B34`, `H12`; `H16` đối chiếu biên tại ngưỡng.

| Cuộc Usage/tháng | Biên gộp, giữ giá và biến phí |
|---:|---:|
| 1,000 | 50,48% |
| 1,500 | 60,01% |
| 2,000 | 64,77% |
| 2,500 | 67,63% |
| 3,000 | 69,53% |

Với Usage A, đổi containment khi cùng số cuộc hợp lệ không tự đổi doanh thu hoặc COGS. Nó đổi số job hoàn thành, chi phí/job, chất lượng và công của khách. Vì vậy containment vẫn là cổng chất lượng cần eval, nhưng biến gãy kinh tế của giá hiện tại là volume và chi phí/cuộc.

**Stress test:** API và retry gấp đôi đưa COGS lên 6.028.323,46đ, biên còn 52,16%, giá giữ sàn 3× là 6.028,32đ/cuộc Usage, vượt trần hiện tại. Hoàn toàn không cache cho biên 52,96% (`cost!H22:H23`). Phải sửa workflow/cache hoặc định vị lại trước mở rộng.

**Phạm vi chi phí:** Hạ tầng giữ mức đề, cần kiểm hóa đơn thực cho lưu trữ, kết nối, eval, hỗ trợ và phí thanh toán. CAC 25 triệu gồm demo/chạy thử theo đề, nằm ngoài biên gộp. Chưa dùng số mẫu để kết luận lãi ròng/runway. Chọn nhà cung cấp kỹ thuật tham chiếu không đồng nghĩa đã mở tài khoản hoặc chấp nhận hợp đồng.
