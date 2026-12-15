# Trạm 3 · Chi phí và giá (ô 2, phần số)

Mô hình đề A, Ca Tối AI, một trung tâm trong một tháng. Giá API là số tham khảo được đề cho, không phải báo giá nhà cung cấp đã chọn. Các phép tính nằm trong `3-cost-price.xlsx`; con số tiền dưới đây làm tròn khi trình bày, công thức giữ đủ độ chính xác.

## Sáu con số

| Con số | Giá trị | Ở đâu trong file |
|---|---|---|
| Chi phí mỗi job (chia cho job hoàn thành) | 1.820,66đ/hội thoại AI hoàn thành | cost, B40 |
| Giá sàn (3 ×) | 5.461,99đ/job, tương đương khoảng 5.462đ | price, B23 và B24 |
| Giá trần (cách bạn chọn) | 12.600.000đ/tháng, tương đương 6.000đ/job ở 2.100 job | price, B29 và B30 |
| Giá bán đề xuất | 6.000đ/job AI hoàn thành | price, B6 |
| Biên lãi gộp | 69,66% trước CAC, chi phí quản lý và thuế | price, B21 |
| Ngưỡng sống còn | Containment ≥ 53,10% để biên đạt 60% | price, B34 |
| Eval hiện tại | 70% theo tình huống đề A, chưa có eval thật | price, B33 |

## Số đi kèm

| Con số | Giá trị | Ở đâu trong file |
|---|---|---|
| Chi phí AI một job, không cache (USD) | 0,0500 USD | cost, B19 |
| Chi phí AI một job, có cache (USD) | 0,0258 USD | cost, B20 |
| Cache tiết kiệm | 48,40% chi phí mô hình trước retry | cost, B21 |
| Tổng chi phí một tháng | 3.823.392đ | cost, B38 |
| Chi phí mỗi job thử | 1.274,46đ | cost, B39 |

**Token và cache.** Không cache: `(8 × 5.000 × 1 + 8 × 250 × 5) / 1.000.000 = 0,05 USD`. Có cache: `(4.000 × 1,25 + 7 × 4.000 × 0,10 + 8 × 1.000 × 1 + 8 × 250 × 5) / 1.000.000 = 0,0258 USD`. Chỉ ghi cache một lần, đọc bảy lần, token mới và đầu ra tính đủ tám lượt. Mỗi cuộc thử vẫn tốn 670,80đ tiền mô hình dù sau đó chuyển người.

| Lớp chi phí | Phép tính tháng | Thành tiền |
|---|---|---:|
| API | 3.000 × 670,80đ | 2.012.400đ |
| Retry | 8% × API | 160.992đ |
| Hạ tầng | Mức đề A | 1.200.000đ |
| HITL: QA nội bộ | 3.000 × 5% × 3 phút / 60 × 60.000đ | 450.000đ |
| HITL: ca chuyển do startup chịu | Biến thể A, khách tự xử lý | 0đ |
| Tổng | API + retry + hạ tầng + QA + phần chuyển người của startup | 3.823.392đ |

Mẫu số đúng: `3.000 × 70% = 2.100` job hoàn thành. Chia cho 3.000 chỉ ra 1.274,46đ/job thử, thấp hơn chi phí/job hoàn thành 30%; đổi từ mẫu số sai sang đúng làm số tăng khoảng 42,86%. QA có 150 cuộc, tương đương 7,5 giờ/tháng (`cost!H8:H9`).

## Biến thể HITL

- Chọn: A
- Lý do (một câu): Trung tâm giữ tư vấn viên xử lý 900 ca khó/tháng nên startup chỉ chịu QA nội bộ; 0đ phần chuyển người không có nghĩa tổng HITL bằng 0 hoặc khách không tốn công.

900 ca × 6 phút tương đương 90 giờ và 5.400.000đ công của trung tâm. Nếu đổi sang B mà giữ giá và lưu lượng, COGS tăng lên 9.223.392đ và biên chỉ còn 26,80% (`cost!H10:H12`). Không được hứa dịch vụ trọn gói ở mức giá này.

## Giá trần: chọn cách nào

- Lý do chọn: Theo nhân công, 50–70% của 18 triệu cho khoảng 9–12,6 triệu đồng/tháng. Theo giá trị, 180 lịch × 30% × 6 triệu = 324 triệu doanh thu liên quan, lấy 10–25% ra 32,4–81 triệu. Hai trần trên chênh 68,4 triệu, tương đương 6,43 lần. Chọn trần nhân công 12,6 triệu theo đầu trên của mẫu đề vì khách dễ kiểm bảng lương hơn doanh thu gia tăng; chưa chứng minh 324 triệu là nhờ AI hoặc 18 triệu lương có thể tiết kiệm toàn bộ.

Ở bộ giả định hiện tại: `5.461,99 ≤ 6.000 ≤ 6.000đ/job`. Giá sát đầu trên hành lang nên phải kiểm mức sẵn lòng trả. 2.100 job đem lại doanh thu 12.600.000đ và lãi gộp 8.776.608đ/tháng, không phải lợi nhuận ròng. Trần theo mỗi job thay đổi khi số job hoàn thành thay đổi.

## Ngưỡng sống còn

- Một câu: Containment tối thiểu để biên ≥60% là 53,10%, so với 70% giả định của đề dư 16,90 điểm phần trăm; để giữ cả sàn 3× phải đạt 63,72%, nên cổng vận hành đề xuất là 64%, hiện dư 6 điểm phần trăm.

Gọi `c` là containment. Với biến thể A và 3.000 cuộc thử, chi phí tháng `C = 3.823.392đ` không đổi theo `c`. Doanh thu `R = 6.000 × 3.000 × c`. Giải `1 − C/R ≥ 60%` cho `c ≥ C / (6.000 × 3.000 × 40%) = 53,1027%`. Kiểm lại ở đúng ngưỡng bằng `price!H16` cho biên 60%.

| Containment | Biên lãi gộp ở giá 6.000đ, giữ 3.000 cuộc thử |
|---:|---:|
| 50% | 57,52% |
| 60% | 64,60% |
| 70% | 69,66% |
| 80% | 73,45% |
| 90% | 76,40% |

Độ nhạy nằm ở `price!G25:H30`. Tại 60% biên vượt mục tiêu 60% nhưng vẫn không giữ được sàn 3×. Cổng 64% được đặt theo ràng buộc chặt hơn, không nhầm hai ngưỡng.

**Biến gây gãy mô hình:** API và retry tăng gấp đôi do token dài hoặc cache không hoạt động thì COGS lên 5.996.784đ, biên còn 52,41%; giá giữ sàn 3× phải lên 8.566,83đ/job, vượt trần nhân công hiện tại (`cost!H17:H20`). Cần giảm token, phục hồi cache hoặc định vị lại, không tự tăng giá qua trần. Khách 2.500 cuộc/tháng tại 70% vẫn có biên 67,75% (`price!H19`), nhưng chưa cam kết kinh tế cho khách ít dùng hơn.

**Phạm vi chi phí và kiểm chứng:** Hạ tầng 1,2 triệu giữ đúng đề, chưa phải hợp đồng vận hành. Trước pilot cần kiểm hóa đơn kết nối, lưu trữ, eval, onboarding, hỗ trợ và phí thanh toán; khoản nào lặp lại theo phục vụ khách phải đưa vào COGS. CAC 25 triệu đã gồm demo/chạy thử theo đề, nằm ngoài biên gộp; phát triển sản phẩm, quản lý chung và thuế chưa được dùng để suy ra lãi ròng. Không bổ sung một khoản 0đ không có căn cứ. Soát lại mô hình khi xuất hiện chi phí thực.
