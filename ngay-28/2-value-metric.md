# Trạm 2 · Đếm cái gì (ô 2)

## Chấm hai trục

| Trục | Mức (Thấp / Trung bình / Cao) | Bằng chứng (eval Day 21, log, …) |
|---|---|---|
| Attribution: đo được việc xong là nhờ AI không? | Trung bình | Ở cấp tác vụ, có thể đối chiếu người xử lý, tác vụ, ca chuyển và ca mở lại theo đặc tả EVIDENCE_PACK.md. Chưa có log thực hoặc báo cáo eval Day 21 để xác nhận chất lượng. 180 lịch × 30% đăng ký không chứng minh doanh thu tăng thêm nhờ AI. |
| Autonomy: AI tự làm từ đầu tới cuối, hay cần người? | Trung bình | Đề A giả định 70% tự hoàn thành và 30% chuyển người. Bảng phạm vi Trạm 1 giữ ca khó, chốt học phí và khiếu nại cho người. Đây là tình huống giả định, không phải kết quả thử nghiệm của sản phẩm đã triển khai. |

## Hai sản phẩm thật để so

| Sản phẩm | Làm việc gì giống bạn | Đơn vị đếm | Giá | Link trang giá | Ngày tra |
|---|---|---|---|---|---|
| Intercom Fin AI Agent | Tự trả lời câu hỏi khách, có cơ chế chuyển tiếp sang người hoặc workflow | Outcome theo định nghĩa Fin; tối đa một outcome trong một hội thoại, phạm vi có thể gồm Procedure hoàn tất dẫn tới handoff | 0,99 USD/outcome. Dùng cùng helpdesk hiện có có mức cam kết tối thiểu, ví dụ 50 outcomes/tháng; không suy thành tổng giá triển khai bằng 0,99 USD | [Intercom Pricing](https://www.intercom.com/pricing) | 15/12/2026 |
| Tidio With Lyro AI, Starter | Trả lời hội thoại trước, chuyển sang nhân viên khi cần | Gói gồm 50 hội thoại/tháng, dùng chung cho AI và người; một hội thoại tính khi người hoặc Lyro phản hồi | 39 USD/tháng nếu trả từng tháng; 390 USD/năm nếu trả năm. 50 lượt Lyro miễn phí ban đầu là một lần, không phải quota AI miễn phí lặp lại | [Tidio pricing, bảng With Lyro AI](https://help.tidio.com/articles/pricing/) | 15/12/2026 |

Giá ghi bằng USD gốc, chưa cộng thuế, add-on hoặc tích hợp riêng; không lấy giá sản phẩm quốc tế làm neo cho trung tâm Việt Nam. Hai quy tắc đếm khác nhau, không so ngang một outcome của Fin với một hội thoại quota của Tidio. Đây cũng chưa là bằng chứng các dịch vụ hỗ trợ trực tiếp Zalo OA như phạm vi đề A.

## Decision Note (3 câu)

1. Đơn vị chọn: Outcome ở cấp tác vụ, cụ thể một hội thoại AI hoàn thành theo Trạm 1, giá đề xuất 6.000đ; không bán theo học viên đăng ký hoặc doanh thu khóa học.
2. Attribution và autonomy, bằng chứng: Cả hai hiện ở mức Trung bình vì đặc tả sự kiện mới cho khả năng đối soát, còn 70% containment là số giả định của đề A; chưa có eval và log thật, nên chưa đủ cơ sở thu tiền outcome trong vận hành thật.
3. Lệch khỏi gợi ý của ma trận, lý do thị trường: Chọn outcome có điều kiện để thử mức sẵn lòng trả cho phần việc thực sự được nhận, kèm QA, cửa sổ mở lại và quyền tranh chấp; nếu pilot không xác minh được attribution và đếm ổn định thì dừng báo giá này, quay lại usage có hạn mức rồi tính lại toàn bộ mô hình.

## Nếu chọn hybrid

- Phần nền cố định mua được: Không chọn hybrid. Giá hiện tại là 6.000đ/hội thoại AI hoàn thành, không thu một phí nền ngầm. Chỉ nhận nhóm 2.500–3.000 cuộc thử/tháng trong pilot để phân bổ hạ tầng. Công suất tối đa phải được thỏa thuận; chưa có giá vượt mức tự động.

**Cổng trước thu tiền thật:** Hoàn tất eval độc lập với dữ liệu thử, chứng minh nguồn của câu trả lời, đối soát đầy đủ sự kiện và để trung tâm xác nhận cách tính hóa đơn. Nếu thiếu bằng chứng thì đây vẫn là giả thuyết định giá, không tự nhận đã đạt attribution cao. Việc chọn outcome khi chưa có bằng chứng thực là hạn chế cần ghi nhận theo RUBRIC §2.
