# Trạm 2 · Đếm cái gì (ô 2)

## Chấm hai trục

| Trục | Mức (Thấp / Trung bình / Cao) | Bằng chứng (eval Day 21, log, …) |
|---|---|---|
| Attribution: đo được việc xong là nhờ AI không? | Trung bình | Có bộ đếm Usage/job và log tham chiếu chạy được trên 30 ca tổng hợp, nhưng chưa có eval LLM hoặc log phụ huynh thật. Không chứng minh được học viên đăng ký do AI gây ra. Xem evidence/EVAL_REPORT.md và ledger_test_results.json. |
| Autonomy: AI tự làm từ đầu tới cuối, hay cần người? | Trung bình | Đề A giả định 70% tự xong và 30% chuyển người. Bộ quy tắc local có 13/30 ca tự trả lời/đặt lịch mô phỏng, do bộ ca cố ý nhiều ngoại lệ; đây không phải ước lượng containment vận hành hoặc chất lượng Claude. |

## Hai sản phẩm thật để so

| Sản phẩm | Làm việc gì giống bạn | Đơn vị đếm | Giá | Link trang giá | Ngày tra |
|---|---|---|---|---|---|
| Intercom Fin AI Agent | Tự trả lời câu hỏi khách, có cơ chế chuyển tiếp sang người hoặc workflow | Outcome theo định nghĩa Fin; tối đa một outcome trong một hội thoại, phạm vi có thể gồm Procedure hoàn tất dẫn tới handoff | 0,99 USD/outcome. Dùng cùng helpdesk hiện có có mức cam kết tối thiểu, ví dụ 50 outcomes/tháng; không suy thành tổng giá triển khai bằng 0,99 USD | [Intercom Pricing](https://www.intercom.com/pricing) | 15/12/2026 |
| Tidio With Lyro AI, Starter | Trả lời hội thoại trước, chuyển sang nhân viên khi cần | Gói gồm 50 hội thoại/tháng, dùng chung cho AI và người; một hội thoại tính khi người hoặc Lyro phản hồi | 39 USD/tháng nếu trả từng tháng; 390 USD/năm nếu trả năm. 50 lượt Lyro miễn phí ban đầu là một lần, không phải quota AI miễn phí lặp lại | [Tidio pricing, bảng With Lyro AI](https://help.tidio.com/articles/pricing/) | 15/12/2026 |

Giá ghi bằng USD gốc, chưa cộng thuế, add-on hoặc tích hợp riêng; không lấy giá sản phẩm quốc tế làm neo cho trung tâm Việt Nam. Hai quy tắc đếm khác nhau, không so ngang một outcome của Fin với một hội thoại quota của Tidio. Đây cũng chưa là bằng chứng các dịch vụ hỗ trợ trực tiếp Zalo OA như phạm vi đề A.


## Decision Note (3 câu)

1. Đơn vị chọn: Usage, 4.200đ cho một hội thoại hợp lệ được tiếp nhận và xử lý một lần, gồm phiên chuyển người kèm ngữ cảnh, tối đa 3.000 cuộc/tháng; job AI hoàn thành vẫn là mẫu số chi phí và chỉ số chất lượng.
2. Attribution và autonomy, bằng chứng: Cả hai ở mức Trung bình, vì bộ kiểm local chứng minh cách xử lý/đếm trên dữ liệu tổng hợp nhưng chưa chứng minh chất lượng LLM hoặc quan hệ nhân quả với đăng ký; Usage chỉ cần sự kiện sử dụng đối soát được thay vì đòi bằng chứng outcome chưa có.
3. Lệch khỏi gợi ý của ma trận, lý do thị trường: Usage có hạn mức chia sẻ rủi ro lượng dùng theo thói quen mua gói hội thoại như Tidio, phù hợp AI còn chuyển người; chưa chọn Outcome hoặc hứa trả theo học viên đăng ký, chỉ xét đổi metric sau eval thật và đối soát ổn định.

## Nếu chọn hybrid

- Phần nền cố định mua được: Không chọn hybrid. Không có phí nền ẩn; 4.200đ/cuộc hợp lệ, tối đa 3.000 cuộc/tháng. Chỉ nhận nhóm dự kiến 2.500–3.000 cuộc/tháng để phân bổ hạ tầng; ít dùng hơn phải báo giá lại bằng mô hình, không tự thu phí tối thiểu chưa thỏa thuận.

**Quy tắc đối soát:** ID theo trung tâm và phiên; không thu trùng, spam, demo hoặc lỗi trước phản hồi. Chuyển người vẫn tính Usage nên phải nêu rõ trên báo giá. Ca sai do lỗi sản phẩm được rà để điều chỉnh hóa đơn theo hợp đồng. Không chia một nhu cầu thành nhiều phiên để tăng phí. Xem `evidence/ledger_test_results.json` và Trạm 1.

**Thay đổi đã làm:** Mô hình Outcome 6.000đ/job ở bản đầu được thay toàn bộ bằng Usage 4.200đ/cuộc. Giá bán có đơn vị mới, còn chi phí/job hoàn thành vẫn chia đúng cho 2.100 job. Đây là thay đổi thực chất về hợp đồng và mẫu số doanh thu, không chỉ đổi tên Outcome thành Usage.
