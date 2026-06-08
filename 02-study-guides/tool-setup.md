---
mo-ta: huong dan thiet lap cong cu thuc hanh va tai khoan ca nhan
trang-thai: active
phien-ban: v1.2
created-at: 2026-05-17 13:37 +07:00
updated-at: 2026-05-29 20:15 +07:00
---

# Hướng dẫn thiết lập công cụ thực hành: tool setup

Tài liệu này hướng dẫn chi tiết cách chuẩn bị tài khoản cá nhân, cài đặt các công cụ thực hành cục bộ và các giải pháp vượt rào cản bảo mật mạng doanh nghiệp trước khi tham gia khóa học **AI thực chiến cho nhân sự nòng cốt - Viettel Net**.

## 1. Chuẩn bị tài khoản cá nhân (Học viên tự chuẩn bị)

Để chủ động trong việc thực hành và sở hữu toàn quyền các sản phẩm do mình làm ra, học viên cần tự đăng ký các tài khoản dịch vụ AI cá nhân sau đây trước khóa học:

### 1.1 Google Gemini API - Google AI Studio (Khuyên dùng & Trải nghiệm Miễn phí)
- **Địa chỉ:** [https://aistudio.google.com/](https://aistudio.google.com/)
- **Cách chuẩn bị:** Đăng nhập bằng tài khoản Google cá nhân hoặc tài khoản Google Workspace của doanh nghiệp (nếu đơn vị đã trang bị Google Pro / Gemini Advanced). Nhấp vào nút **Get API Key** và tạo một khóa API mới.
- **Ưu điểm vượt trội:** Google AI Studio cung cấp hạn mức miễn phí (Free Tier) cực kỳ hào phóng cho các mô hình thế hệ mới (như `gemini-1.5-flash`, `gemini-2.0-flash` hoặc các dòng gemini-3 thế hệ mới). Học viên **không cần liên kết thẻ thanh toán quốc tế** và **không mất phí** mà vẫn có thể thực hành đầy đủ các bài lab về Agent, RAG và Workflow trên lớp.
- **Mục đích:** Tạo API Key chính để kết nối vào các quy trình n8n và tác nhân AI thực hành.

### 1.2 OpenAI API Platform (Tùy chọn nâng cao)
- **Địa chỉ:** [https://platform.openai.com/](https://platform.openai.com/)
- **Cách chuẩn bị:** Đăng ký tài khoản, truy cập mục **Settings > Billing**, liên kết thẻ thanh toán quốc tế cá nhân (VISA/Mastercard) và nạp tiền (Top-up) tối thiểu **5 USD** đến **10 USD**.
- **Mục đích:** Sử dụng làm API Key dự phòng để thực hành, so sánh chất lượng phản hồi và cấu trúc JSON đầu ra giữa các dòng mô hình (GPT-4o vs Gemini).
- **Lưu ý:** Không sử dụng tài khoản ChatGPT Plus (bản web 20 USD/tháng) vì dịch vụ API yêu cầu tài khoản API Platform riêng biệt.

### 1.3 n8n Cloud (Khuyên dùng cho phần AI Workflow)
- **Địa chỉ:** [https://n8n.io/](https://n8n.io/)
- **Cách chuẩn bị:** Đăng ký tài khoản n8n Cloud để sử dụng gói dùng thử miễn phí **14 ngày (Free Trial)**.
- **Mục đích:** Thiết kế trực quan các quy trình tự động hóa thông minh (Smart Ticket Triage).

### 1.4 GitHub cá nhân (Bắt buộc cho Vibe Coding)
- **Địa chỉ:** [https://github.com/](https://github.com/)
- **Cách chuẩn bị:** Đăng ký một tài khoản cá nhân miễn phí.
- **Mục đích:** Quản lý mã nguồn, lưu trữ bộ Implementation Kit và nộp bài tốt nghiệp.

---

## 2. Cài đặt các công cụ cục bộ (Local Tools)

Để bảo đảm an toàn dữ liệu và có phương án dự phòng khi mất mạng internet, học viên cần cài đặt sẵn các phần mềm sau trên máy tính cá nhân:

### 2.1 Cài đặt Ollama (Trình chạy mô hình AI cục bộ)
- **Tải về:** [https://ollama.com/](https://ollama.com/) (Tải phiên bản phù hợp với OS Windows).
- **Mô hình khuyến nghị:** Mở PowerShell và chạy lệnh sau để tải mô hình siêu nhẹ tối ưu tiếng Việt và JSON:
  ```powershell
  ollama run qwen3.5:1.5b-instruct
  ```
- **Đối với máy cấu hình mạnh (RAM >= 16GB):** Tải thêm mô hình chuyên viết code:
  ```powershell
  ollama run qwen3.5-coder:7b
  ```

### 2.2 Visual Studio Code & Git
- **VS Code:** Tải và cài đặt tại [https://code.visualstudio.com/](https://code.visualstudio.com/)
- **Git:** Tải và cài đặt tại [https://git-scm.com/](https://git-scm.com/)

---

## 3. Khắc phục rào cản bảo mật mạng Viettel Net (Critical Gotchas)

Do môi trường làm việc tại Viettel Net có tính bảo mật cao, máy tính doanh nghiệp và mạng nội bộ có thể chặn các cổng kết nối API hoặc quyền cài đặt phần mềm. Học viên cần lưu ý các giải pháp sau:

### 3.1 Quyền Administrator trên máy tính Viettel
- Nếu máy tính do tổng công ty cấp bị khóa quyền cài đặt phần mềm (như Docker, VS Code, Git, Ollama), học viên cần gửi yêu cầu phê duyệt cài đặt tạm thời tới bộ phận IT nội bộ tối thiểu **3 ngày trước khóa học** với lý do phục vụ đào tạo kỹ thuật.
- Khuyến khích sử dụng laptop cá nhân không bị chặn quyền nếu được phép mang vào khu vực đào tạo.

### 3.2 Vượt rào cản Firewall/Proxy khi kết nối API
- **Sử dụng Hotspot cá nhân:** Mạng nội bộ Viettel Net thường chặn các kết nối tới cổng API của OpenAI/Anthropic. Trong thời gian thực hành, học viên nên sử dụng kết nối mạng cá nhân (chia sẻ kết nối 4G/5G Viettel từ điện thoại di động).
- **Thiết lập Proxy trong n8n/Python:** Nếu bắt buộc phải dùng mạng nội bộ, giảng viên sẽ hỗ trợ cấu hình biến môi trường Proxy (`HTTP_PROXY` / `HTTPS_PROXY`) trong buổi Technical Run-through.
- **Giải pháp Fallback hoàn hảo:** Sử dụng hoàn toàn mô hình AI cục bộ qua **Ollama local** kết nối trực tiếp với n8n local chạy trên máy cá nhân để bảo đảm 100% dữ liệu không đi ra ngoài internet.

