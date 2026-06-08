---
mo-ta: Bang kiem rui ro va kiem soat cho bai toan tro ly nhan su gia lap
trang-thai: active
phien-ban: v1.0
created-at: 2026-06-08 11:15 +07:00
updated-at: 2026-06-08 11:15 +07:00
---

# Bảng kiểm rủi ro và kiểm soát

## Dữ liệu

- [x] Không dùng dữ liệu thật của VTN
- [x] Không dùng thông tin khách hàng thật
- [x] Không dùng IP thật, mã trạm thật hoặc cấu hình thật
- [x] Có dữ liệu mô phỏng thay thế
- [x] Có mô tả nguồn dữ liệu mô phỏng

## Phân quyền và điểm kết nối

- [x] Không dùng token thật
- [x] Không dùng API key thật
- [x] Không hard-code thông tin bí mật
- [x] Không đưa API key hoặc token vào prompt, ảnh chụp màn hình, log, n8n export hoặc bài nộp
- [x] Nếu mô tả điểm kết nối (endpoint), chỉ dùng endpoint giả lập
- [x] Quyền truy cập trong bài thực hành là quyền đọc hoặc quyền mô phỏng

## Con người trong vòng lặp

- [x] Có bước con người trong vòng lặp (human in the loop)
- [x] Có người chịu trách nhiệm duyệt đầu ra
- [x] Có tiêu chí duyệt hoặc từ chối
- [x] Không để AI tự quyết định việc có rủi ro kỹ thuật, pháp lý, nhân sự hoặc vận hành

## Nhật ký và truy vết

- [x] Có lưu đầu vào mẫu
- [x] Có lưu đầu ra mẫu
- [x] Có ghi phiên bản prompt hoặc hướng dẫn
- [x] Có ghi trạng thái thành công hoặc lỗi
- [x] Có cách truy lại lý do AI đưa ra kết quả
- [x] Nhật ký vận hành chỉ chứa dữ liệu phi nhạy cảm

## Lan can an toàn

- [x] Có quy tắc từ chối nếu câu hỏi vượt phạm vi
- [x] Có quy tắc không suy đoán khi thiếu dữ liệu
- [x] Có quy tắc yêu cầu trích dẫn hoặc nêu căn cứ khi dùng tài liệu
- [x] Có quy tắc chuyển sang con người khi rủi ro cao

---

## Phân tích rủi ro bảo mật & Tuân thủ PII và Đề xuất Rào cản an toàn (Guardrails)

Dưới đây là phân tích chi tiết về 4 rủi ro chính liên quan đến bảo mật thông tin và tuân thủ dữ liệu nhạy cảm (PII), kèm theo các rào cản an toàn (guardrails) tương ứng được thiết lập cho bài toán Trợ lý chính sách nhân sự giả lập:

### Rủi ro 1: Rò rỉ thông tin cá nhân nhạy cảm thực tế (PII thật) do người dùng tự ý nhập vào khung chat
- **Mô tả rủi ro**: Trong quá trình sử dụng hệ thống giả lập, người dùng có thể vô tình hoặc cố ý nhập các thông tin cá nhân thật (như Họ tên thật, Số điện thoại thật, Số tài khoản ngân hàng, Mã số nhân viên thật, hoặc thông tin y tế nhạy cảm) khi đặt câu hỏi (ví dụ: *"Tôi tên là Nguyễn Văn A, SĐT 0987xxx, muốn xin nghỉ phép..."*). Thông tin này có thể bị gửi trực tiếp lên API của bên thứ ba hoặc lưu lại trong nhật ký hệ thống (logs) chưa mã hóa.
- **Rào cản an toàn (Guardrail) đề xuất**:
  1. **Bộ lọc đầu vào tự động (PII Anonymization Node)**: Xây dựng một module trung gian sử dụng biểu thức chính quy (Regex) và mô hình nhận diện thực thể có tên (NER) để tự động phát hiện và che giấu (redact/mask) các chuỗi ký tự định dạng số điện thoại, email, số tài khoản trước khi dữ liệu được chuyển đến LLM. Thay thế các thông tin nhạy cảm này bằng các nhãn giả lập như `[REDACTED_PHONE]`, `[REDACTED_NAME]`.
  2. **Hướng dẫn người dùng (UI Banner & System Prompt)**: Hiển thị thông báo cảnh báo rõ ràng trên giao diện chat yêu cầu người dùng không nhập thông tin thật. Đồng thời, cấu hình System Prompt quy định rõ: *"Tuyệt đối không xử lý và không lặp lại bất kỳ thông tin cá nhân cụ thể nào của người dùng trong phản hồi."*

### Rủi ro 2: AI tự bịa đặt chính sách nhân sự (Hallucination) dẫn đến nhân viên thực hiện sai quy trình
- **Mô tả rủi ro**: LLM có xu hướng tự sinh thông tin (hallucinate) khi gặp câu hỏi phức tạp hoặc câu hỏi không có câu trả lời rõ ràng trong tài liệu. Nếu AI tự bịa ra chính sách (ví dụ: trả lời rằng *"Nhân viên được nghỉ phép năm lên tới 30 ngày"* hoặc *"Chi phí khách sạn được thanh toán 5 triệu đồng/đêm"* trong khi chính sách giả lập quy định thấp hơn), người dùng có thể tin tưởng và thực hiện theo, gây ra thiệt hại về mặt vận hành hoặc tranh chấp nội bộ.
- **Rào cản an toàn (Guardrail) đề xuất**:
  1. **Giới hạn tri thức (RAG Guardrail)**: Sử dụng phương pháp RAG (Retrieval-Augmented Generation) để giới hạn phạm vi tri thức của mô hình. Chỉ cung cấp những đoạn văn bản liên quan trực tiếp từ file chính sách giả lập làm ngữ cảnh (Context) duy nhất cho LLM.
  2. **Quy tắc nghiêm ngặt trong Prompt (Strict Anchoring)**: Đưa quy định bắt buộc vào System Prompt: *"Bạn chỉ được phép trả lời dựa trên thông tin được cung cấp trong ngữ cảnh. Nếu câu hỏi không có câu trả lời trực tiếp trong ngữ cảnh hoặc thông tin không đủ để kết luận, bạn phải trả lời rõ ràng: 'Tôi không tìm thấy thông tin này trong tài liệu chính sách hiện tại. Vui lòng liên hệ bộ phận Nhân sự để được hỗ trợ.' Tuyệt đối không tự suy đoán hoặc sáng tạo."*
  3. **Đặt tham số sáng tạo thấp**: Cấu hình tham số `temperature = 0.0` để tối thiểu hóa tính ngẫu nhiên và sáng tạo của mô hình.

### Rủi ro 3: Rò rỉ thông tin cấu hình và lộ lọt mã khóa API (API Keys / Credentials) của doanh nghiệp
- **Mô tả rủi ro**: Các khóa kết nối API (như Gemini API Key) hoặc token xác thực của hệ thống nếu không được quản lý tốt có thể bị ghi cứng (hard-code) vào mã nguồn Python, đưa vào nội dung prompt hoặc vô tình lưu lại trong các tệp xuất bản vẽ của n8n (n8n JSON exports). Điều này có thể dẫn đến việc kẻ xấu lợi dụng để chiếm đoạt tài nguyên API hoặc tấn công vào hệ thống.
- **Rào cản an toàn (Guardrail) đề xuất**:
  1. **Sử dụng biến môi trường (Environment Variables)**: Tuyệt đối không lưu trực tiếp API key vào mã nguồn hoặc file cấu hình. Sử dụng biến môi trường `.env` hoặc hệ thống quản lý mã khóa bí mật (Secret Store) an toàn trên môi trường chạy n8n/Python.
  2. **Cấu hình loại trừ thông tin nhạy cảm trong Git**: Đưa các file cấu hình chứa key như `.env` hoặc các file lưu trữ nội bộ vào danh sách loại trừ `.gitignore` để tránh đẩy lên kho lưu trữ mã nguồn chung.

### Rủi ro 4: AI tự động đưa ra quyết định duyệt hoặc từ chối đơn yêu cầu mà không qua kiểm duyệt của con người
- **Mô tả rủi ro**: Trợ lý AI tự động phản hồi xác nhận đơn xin nghỉ phép đã được phê duyệt thành công hoặc tự động xác nhận hóa đơn thanh toán công tác phí hợp lệ mà không có sự tham gia của cán bộ quản lý. Điều này vi phạm nghiêm trọng quy trình kiểm soát nội bộ và phân nhiệm của tổ chức.
- **Rào cản an toàn (Guardrail) đề xuất**:
  1. **Phân định rõ vai trò của AI**: AI chỉ đóng vai trò là trợ lý hỗ trợ tìm kiếm, giải đáp thông tin và soạn thảo văn bản nháp (Drafting Assistant), tuyệt đối không có quyền ra quyết định hoặc thay đổi trạng thái dữ liệu trên bất kỳ hệ thống nào.
  2. **Chốt chặn con người duyệt (HITL)**: Thiết lập luồng phê duyệt bắt buộc đối với tất cả các nghiệp vụ có tính chất tác động (như gửi yêu cầu duyệt phép, duyệt hóa đơn). AI chỉ tổng hợp thông tin và điền sẵn biểu mẫu nháp, sau đó gửi đến tài khoản của cán bộ quản lý/HR để kiểm tra tính chính xác và thực hiện phê duyệt thủ công bằng một cú nhấp chuột.

---

## Kết luận

| Mục | Kết luận |
| --- | --- |
| Bài toán đủ an toàn để làm trong lớp? | **Có** |
| Điều kiện cần sửa trước khi chốt | Không sử dụng bất kỳ thông tin thực tế nào của đơn vị; Đảm bảo cấu hình biến môi trường an toàn cho Gemini API Key. |
| Người xác nhận | Toàn thể thành viên Nhóm Học Viên |

## Ghi chú

Bảng này là rà rủi ro sơ bộ ở session 01, không thay thế bảng kiểm tuân thủ trước khi thí điểm trong session 06.
