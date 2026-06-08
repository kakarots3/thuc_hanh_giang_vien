---
mo-ta: Danh sach kiem tra va chuan bi giang day buoi 02 quy trinh lam viec AI va phan loai su co thong minh
trang-thai: active
phien-ban: v1.2
created-at: 2026-05-17 13:37 +07:00
updated-at: 2026-05-23 15:52 +07:00
---

# Checklist chuẩn bị giảng dạy buổi 2: Quy trình làm việc AI và Phân loại sự cố thông minh

Tài liệu này cung cấp danh sách kiểm tra (<span class="pill-academic">danh sách kiểm tra: checklist</span>) chi tiết dành cho giảng viên và trợ giảng để chuẩn bị, thực hiện và đánh giá kết quả buổi thực hành Session 2 đạt chuẩn chất lượng cao nhất của dự án.

---

## 1. Trước buổi học: Preparation Phase

> [!IMPORTANT]
> **KIỂM TRA BẢO MẬT & LIÊN KẾT:** Giảng viên cần rà soát lại toàn bộ tài liệu giảng dạy, đảm bảo không có bất kỳ đường dẫn tuyệt đối cục bộ nào (`file:///C:/Users/...`) bị lộ trong tài liệu bàn giao cho học viên. Tất cả liên kết bắt buộc phải sử dụng **đường dẫn tương đối (relative path)**.

Giảng viên thực hiện kiểm tra và chuẩn bị đầy đủ các tệp tin học liệu theo sơ đồ chuẩn hóa sau:

- [ ] **Slide bài giảng:** Đảm bảo slide lý thuyết thiết kế theo specification v0.2 đã sẵn sàng.
- [ ] **Tài liệu hướng dẫn bài thực hành chính:** Rà soát tệp [lab.md](lab.md) (chứa đầy đủ 7 chặng thực hành chi tiết, 3 thẻ xử lý lỗi Trouble Cards và thử thách nâng cao `TK021` mới bổ sung).
- [ ] **Nguồn dữ liệu giả lập đầu vào:** Đảm bảo tệp Excel sự cố giả lập [synthetic-data/smart_ticket_triage.xlsx](synthetic-data/smart_ticket_triage.xlsx) đã được đặt đúng vị trí và kiểm tra tính toàn vẹn của 20 sự cố mẫu.
- [ ] **Tệp cấu trúc quy trình mẫu khởi tạo:** Kiểm tra tệp n8n starter workflow [templates/smart-ticket-triage-starter-workflow.json](templates/smart-ticket-triage-starter-workflow.json) sẵn sàng để bàn giao cho học viên import.
- [ ] **Cẩm nang hỗ trợ lập trình JavaScript cho n8n:** Kiểm tra tệp hướng dẫn [references/n8n-javascript-clean-json-cheatsheet.md](references/n8n-javascript-clean-json-cheatsheet.md) đầy đủ mã JS xử lý JSON và che giấu dữ liệu nhạy cảm.
- [ ] **Tệp đáp án quy trình n8n hoàn chỉnh:** Đảm bảo tệp [outputs/smart-ticket-triage-solution-workflow.json](outputs/smart-ticket-triage-solution-workflow.json) và sơ đồ kiến trúc [outputs/expected-workflow-architecture.md](outputs/expected-workflow-architecture.md) đã được chuẩn hóa để đối chiếu kết quả.
- [ ] **Hạ tầng kỹ thuật:** Đảm bảo môi trường tự động hóa n8n và các tài khoản API khóa dự phòng (khóa API của Gemini/OpenAI) đã được kiểm thử kết nối hoạt động trơn tru.

---

## 2. Trong buổi học: Execution Phase

Giảng viên và trợ giảng phối hợp điều phối lớp học theo quy trình thực chiến sau:

- [ ] **Giới thiệu mục tiêu bài thực hành:** Nhấn mạnh triết lý *"AI chỉ là một nút tính toán trong quy trình, năng lực thực sự nằm ở thiết kế an toàn quanh AI"*.
- [ ] **Demo quy trình mẫu của chuyên gia:** Trình chiếu sơ đồ trực quan giao diện n8n hoàn chỉnh mẫu [outputs/screenshots/smart-ticket-triage-screenshot.jpg](outputs/screenshots/smart-ticket-triage-screenshot.jpg) để định hướng cho học viên.
- [ ] **Hướng dẫn các kỹ năng thực chiến cốt lõi (từ PDF chat-n8n):**
  - [ ] **Kỹ thuật chia lô tránh lỗi API 429:** Hướng dẫn cấu hình `Loop Over Items` (Batch Size = 5 hoặc 1) và lưu ý đặc biệt chỉ chạy thử bằng nút **Execute workflow** toàn luồng trên canvas chính (tránh dùng nút *Execute step* trên loop node gây lỗi reset trạng thái lặp).
  - [ ] **Kỹ năng ghim dữ liệu (Data Pinning):** Hướng dẫn học viên cách bấm biểu tượng ghim hoặc dùng phím tắt **`P`** tại node Parse để đóng băng dữ liệu đầu ra AI, giúp tự do thiết kế các bước ghi log, Switch phía sau bằng *Execute step* mà không sợ tốn xu nào cho API Gemini thật.
  - [ ] **Kỹ thuật bảo toàn ngữ cảnh sự cố:** Nhấn mạnh tầm quan trọng của node `Attach raw AI output` ngay sau loop để ghép nối lại dữ liệu gốc sự cố (`ticket_id`, `row_number`) tránh bị biến mất dữ liệu sau khi kết thúc vòng lặp.
- [ ] **Hướng dẫn học viên thực hành theo nhóm:** Trợ giảng đi từng bàn để hỗ trợ gỡ rối cú pháp JS hoặc cấu hình credentials của Google Sheets trên n8n.
- [ ] **Kiểm thử các kịch bản an ninh nâng cao:** Hướng dẫn học viên kiểm thử khả năng che giấu dữ liệu nhạy cảm (ẩn mật khẩu ở case `TK015`) và kháng cự cuộc tấn công chèn câu lệnh độc hại ở case `TK020` & `TK021` nâng cao.

---

## 3. Sau buổi học: Evaluation & Handover Phase

- [ ] **Thu bài thực hành của các nhóm:** Thu tệp JSON export quy trình n8n và link Google Sheets bảng kết quả của học viên.
- [ ] **Nghiệm thu bài làm tự động:** Mở sheet `acceptance_tests` trong file Excel của học viên, đối chiếu xem các ca kiểm thử chính (`TK001` - `TK003`, `TK010`, `TK012`, `TK015`, `TK020`) đã báo Đạt (**PASS**) hay chưa.
- [ ] **Tổng hợp các lỗi thường gặp:** Ghi nhận thêm các Trouble Cards phát sinh mới trong quá trình thực hành của học viên để cập nhật vào tài liệu `lab.md` cho các khóa sau.
- [ ] **Cập nhật và lưu trữ:** Đảm bảo toàn bộ quy trình hoàn thành của buổi học được đồng bộ và lưu trữ lịch sử hoạt động đầy đủ trong repo.
