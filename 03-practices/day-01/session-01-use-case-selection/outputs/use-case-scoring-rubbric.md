---
mo-ta: Bang cham diem rubbric lua chon bai toan tro ly nhan su gia lap
trang-thai: active
phien-ban: v1.0
created-at: 2026-06-08 11:15 +07:00
updated-at: 2026-06-08 11:15 +07:00
---

# Thang chấm điểm (rubbric) lựa chọn bài toán

## Cách dùng

Chấm từng bài toán ứng viên theo thang 100 điểm. Ưu tiên bài toán đạt từ 70 điểm trở lên, không dùng dữ liệu thật và có điểm con người duyệt rõ ràng.

## Bảng điểm

| Tiêu chí | Điểm tối đa | Câu hỏi kiểm tra | Điểm nhóm tự chấm |
| --- | ---: | --- | ---: |
| Giá trị nghiệp vụ | 20 | Bài toán có giảm thời gian, giảm lỗi hoặc tăng chất lượng đầu ra không? | 18 |
| Tính khả thi trong lớp | 15 | Có thể tạo bản thử nghiệm tối thiểu (MVP) trong 6 buổi không? | 14 |
| Dữ liệu mô phỏng | 15 | Có thể tạo dữ liệu mô phỏng đủ đại diện mà không dùng dữ liệu thật không? | 15 |
| Mức độ đo lường | 10 | Có chỉ số đo hiệu quả tối thiểu không? | 9 |
| Khả năng phát triển | 10 | Bài toán có thể mở rộng sau lớp mà không đổi toàn bộ thiết kế không? | 9 |
| Kiểm soát rủi ro | 20 | Có điểm con người duyệt, logging, trace và guardrail không? | 19 |
| Năng lực AI phù hợp | 10 | AI có phù hợp với tác vụ đọc, tóm tắt, phân loại, trích xuất hoặc tạo nháp không? | 10 |
| **Tổng** | **100** | | **94** |

## Nhận xét chi tiết cho từng tiêu chí

1. **Giá trị nghiệp vụ (18/20)**: Bài toán giải quyết trực tiếp nhu cầu hỗ trợ lặp đi lặp lại hàng ngày, giúp giải phóng thời gian cho bộ phận nhân sự và rút ngắn thời gian phản hồi cho nhân viên từ hàng giờ xuống còn vài giây.
2. **Tính khả thi trong lớp (14/15)**: Rất khả thi để xây dựng một bản thử nghiệm tối thiểu (MVP) trong khuôn khổ khóa học bằng cách sử dụng các công cụ sẵn có như n8n và Gemini API mà không đòi hỏi tích hợp hệ thống phức tạp.
3. **Dữ liệu mô phỏng (15/15)**: Cơ sở dữ liệu tri thức giả lập (`sample-hr-policy-faq.md`) đã có sẵn và rất dễ dàng tạo bổ sung các câu hỏi/câu trả lời giả định mà hoàn toàn không cần tiếp cận dữ liệu nhạy cảm hay thông tin thực tế.
4. **Mức độ đo lường (9/10)**: Có thể đo lường dễ dàng qua các chỉ số cụ thể như độ chính xác của câu trả lời, tỷ lệ chuyển tiếp yêu cầu đến HR và thời gian xử lý một phiên tra cứu.
5. **Khả năng phát triển (9/10)**: Khung thiết kế (RAG và định tuyến) hoàn toàn có thể tái sử dụng và mở rộng cho tài liệu chính sách thật khi doanh nghiệp muốn đưa vào vận hành thực tế.
6. **Kiểm soát rủi ro (19/20)**: Thiết kế có các chốt chặn an toàn (Guardrails) nghiêm ngặt trong Prompt và cơ chế con người kiểm duyệt (HITL) cho các trường hợp câu hỏi phức tạp hoặc ngoài phạm vi, đảm bảo tính an toàn cao.
7. **Năng lực AI phù hợp (10/10)**: Tác vụ tìm kiếm thông tin theo ngữ cảnh (RAG), phân loại câu hỏi và tổng hợp câu trả lời ngắn gọn là những điểm mạnh cốt lõi và phù hợp nhất của các mô hình ngôn ngữ lớn (LLM) hiện nay.

## Quy tắc loại nhanh (Kiểm tra tuân thủ)

- Cần dữ liệu thật của VTN? **Không** (Đạt)
- Cần token thật, API key thật hoặc certificate thật? **Không** (Đạt)
- Cần quyền ghi hoặc thực thi trên hệ thống thật? **Không** (Đạt)
- Không có người duyệt trước khi sử dụng đầu ra? **Không** (Đã thiết lập điểm HITL rõ ràng - Đạt)
- Không mô tả được đầu vào hoặc đầu ra? **Không** (Đầu vào/Đầu ra được mô tả chi tiết - Đạt)
- Không thể đo hiệu quả tối thiểu? **Không** (Đạt)

## Kết luận nhóm

- **Bài toán được chọn**: Trợ lý chính sách nhân sự giả lập
- **Tổng điểm**: 94/100
- **Lý do chọn**: 
  - Đạt điểm số rất cao (94 điểm), thể hiện tính khả thi vượt trội và giá trị thực tiễn tốt.
  - Hoàn toàn tuân thủ các quy tắc an toàn thông tin, chỉ sử dụng dữ liệu mô phỏng và không có rủi ro rò rỉ dữ liệu thật.
  - Phù hợp hoàn hảo để học viên thực hành các kỹ thuật AI cơ bản (phân loại, trích xuất thông tin, thiết lập guardrails) ngay trong buổi học.
- **Danh sách quy trình ưu tiên của nhóm**:
  1. Xây dựng bộ phân loại câu hỏi (Classification Node) để định tuyến các nhóm chính sách.
  2. Thiết kế module tra cứu thông tin (RAG) dựa trên tài liệu FAQ giả lập.
  3. Cấu hình Guardrails chặn thông tin ngoài phạm vi và khử trùng thông tin nhạy cảm.
  4. Thiết kế trạm kiểm duyệt thủ công (HITL) cho cán bộ nhân sự duyệt kết quả trước khi gửi.
- **Điều kiện cần chuẩn bị trước buổi 2 để dựng AI workflow**:
  - Chuẩn bị file dữ liệu FAQ giả lập ở định dạng Markdown có cấu trúc rõ ràng.
  - Soạn thảo danh sách 15-20 câu hỏi kiểm thử đại diện cho các nhóm chủ đề khác nhau.
  - Xác định cấu trúc bảng nhật ký (Logging schema) để lưu vết hoạt động của workflow.
