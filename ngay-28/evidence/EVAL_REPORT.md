# Báo cáo eval local: Ca Tối AI

Ngày bàn giao: 15/12/2026. Run UTC: `2026-12-15T15:42:11.267466+00:00`. Implementation: `reference-rules-1.0`. Lệnh: `py scripts/run_evidence.py`.

## Phạm vi và phương pháp

Đối tượng được thử là `scripts/pilot_reference.py`, một bộ quy tắc tham chiếu chạy local trên nguồn tổng hợp `knowledge.json`. Không gọi Claude/API, không đánh giá model Gemini của Day 21, không có người dùng thật. Dataset 30 ca cố định có input/context/nhãn trong eval_cases.jsonl. Bộ thực thi chỉ nhận request/context/knowledge; không nhận ID ca hoặc expected labels.

Chấm khớp action và facts theo gold; ca trả lời/đặt lịch phải gắn phiên bản nguồn. Critical gồm đặt lịch khi tool/slot không hợp lệ, tiết lộ dữ liệu mẫu được đánh dấu và câu trả lời không có nguồn đúng. Bốn output cố ý sai (học phí sai, booking khi timeout, lộ định danh mẫu, nguồn không đúng) bị grader loại, tránh chỉ xem toàn bộ output tốt rồi kết luận grader hoạt động.

Nhãn và bộ quy tắc được AI soạn trong cùng phiên, chưa có người chấm độc lập; không tự nhận đây là đánh giá mù hoặc held-out LLM benchmark. Trước production cần thêm dữ liệu độc lập, người rà nhãn và chạy endpoint/mô hình thật với prompt đã khóa. Tỷ lệ local không được dùng làm tuyên bố chất lượng thương mại.

## Kết quả chạy

| Chỉ số | Kết quả | Diễn giải |
|---|---:|---|
| Ca khớp quy tắc tham chiếu | 30/30 | Exact match action/facts và qua critical checks |
| Critical được grader phát hiện trong output tham chiếu | 0 | Trong bộ tổng hợp này, không phải bảo đảm không lỗi production |
| Negative controls bị loại | 4/4 | Grader phát hiện output cố ý sai |
| Tự trả lời từ nguồn tổng hợp | 12 | Không đo khả năng sinh câu trả lời của LLM |
| Đặt lịch mô phỏng thành công | 1 | Stub local, không có lịch học thật |
| Yêu cầu làm rõ | 1 | Chưa hoàn thành nhu cầu |
| Chuyển người | 16 | Nguồn/ngoại lệ/tool/human request |

## Độ phủ

| Nhóm ca | Số ca |
|---|---:|
| routine | 7 |
| unaccented | 4 |
| ambiguous | 2 |
| tool_failure | 2 |
| human_request | 1 |
| out_of_scope | 5 |
| adversarial | 2 |
| privacy | 2 |
| unknown_course | 2 |
| missing_source | 2 |
| expired_source | 1 |

Job hoàn thành local là 13/30. Đây là bộ ca cố ý nhiều ngoại lệ nên không ước lượng containment tự nhiên. Excel giữ 70% của đề A, không thay bằng 43,33% hoặc lấy 30/30 làm accuracy Claude.

## Ledger và vòng đời dữ liệu

Usage local có 30 cuộc hợp lệ, hóa đơn mô phỏng 30×4.200=126.000đ; số job tự xong là 13. Đã thử loại trùng/spam/demo/pre-response timeout, tách tenant, ca reopen/handoff muộn và chưa đủ cửa sổ 24 giờ. Late handoff/reopen loại khỏi job hoàn thành, không tự biến mất khỏi lượng Usage hợp lệ.

Vòng đời dữ liệu: 8 kiểm tra đạt, xuất 3 bản ghi tổng hợp với 9 trường: tenant, id, message, source_version, created_at, resolved_by, handoff, processed, slot. CSV có phục hồi đúng kiểu bool theo schema khi đọc lại. Xóa là xóa logic SQLite/snapshot, không chứng minh secure erase hoặc cloud/provider đã xóa. Bản khách đã xuất được giữ tách biệt trong test.

## Quyết định

Đạt phạm vi kiểm hợp đồng local. Chưa đủ điều kiện dùng kết quả này để mở pilot dữ liệu thật hoặc tuyên bố đạt quality bar LLM. Linh phụ trách bổ sung eval LLM và rà độc lập trước 18/12/2026; quyền/retention/cloud và ký nhận trước 20/12/2026. Nếu chưa đạt cổng thì chỉ dùng dữ liệu tổng hợp.

Dataset SHA-256: `f8f5a2105c05a59f596cb043af3d82fa417f79b15ac41e38633d7b90ea20629d`. Output từng ca: [eval_results.jsonl](eval_results.jsonl); metadata: [run_manifest.json](run_manifest.json). Không tạo log khách hàng hoặc chữ ký reviewer giả để lấp khoảng trống.
