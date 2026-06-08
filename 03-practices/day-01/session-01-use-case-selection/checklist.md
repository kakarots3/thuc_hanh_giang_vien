---
mo-ta: checklist van hanh session 01 chon bai toan an toan va khoi dong case 10
trang-thai: active
phien-ban: v3.0
created-at: 2026-05-17 13:37 +07:00
updated-at: 2026-05-26 17:00 +07:00
---

# Session checklist

## Trước buổi học

- [ ] Slide session 01 đã sẵn sàng.
- [ ] Lab guide đã được rà với instructor guide session 01.
- [ ] Đã rà `02-study-guides/case-studies.md`, đặc biệt bài toán 10 - Smart Ticket Triage.
- [ ] Dữ liệu mô phỏng đã kiểm tra, không chứa dữ liệu thật của VTN.
- [ ] Template one-pager, rubbric, risk checklist, first prompt và Case 10 workflow brief đã sẵn sàng.
- [ ] n8n local/cloud của giảng viên đã mở được.
- [ ] Antigravity IDE/CLI trên máy giảng viên đã chạy được.
- [ ] Gemini API dùng cho demo đã được cấu hình qua biến môi trường, secret store hoặc tài khoản demo.
- [ ] Bộ ảnh thị phạm trong `outputs/screenshots/` nếu có đã được kiểm duyệt: không email thật, API key, token, đường dẫn cá nhân, tab trình duyệt nhạy cảm hoặc dữ liệu thật.
- [ ] Đã nhắc học viên tạo tài khoản n8n cloud trước buổi học nếu lớp dùng n8n cloud.

## Trong buổi học

### Phần A: Demo dẫn nhập

- [ ] Giới thiệu mục tiêu session 01 và phân biệt demo dẫn nhập với bài thực hành của học viên.
- [ ] Demo WOW: Antigravity CLI tóm tắt log O&M giả lập thành báo cáo 1 trang.
- [ ] Nhấn mạnh demo chỉ dùng dữ liệu mô phỏng đã chuẩn bị trước.

### Phần B: Thực hành có hướng dẫn

- [ ] Học viên kiểm tra n8n mở được.
- [ ] Học viên kiểm tra Antigravity IDE mở được.
- [ ] Học viên kiểm tra Gemini API hoặc tài khoản demo hoạt động.
- [ ] Học viên tạo `first-prompt.md` từ template.
- [ ] Trợ giảng hỗ trợ nhóm không kết nối được API bằng phương án prompt Markdown offline.

### Phần C: Bài tập nhóm chọn case

- [ ] Học viên chọn 2-3 bài toán ứng viên từ `case-studies.md`, sample use cases hoặc ý tưởng của đơn vị.
- [ ] Học viên điền one-pager bản nháp cho case nhóm chọn.
- [ ] Học viên chấm thang điểm: rubbric cho 2-3 bài toán ứng viên.
- [ ] Học viên rà risk checklist sơ bộ.
- [ ] Trợ giảng kiểm tra bài toán không dùng dữ liệu thật và có điểm con người trong vòng lặp: HITL.

### Phần D: Workflow brief Case 10

- [ ] Tất cả nhóm mở `templates/case-10-workflow-brief.md`.
- [ ] Tất cả nhóm xác định input fields, output fields, routing rules, Unknown branch, HITL trigger và logging fields cho Case 10.
- [ ] Logging fields chỉ gồm dữ liệu phi nhạy cảm.
- [ ] Giảng viên nhắc rõ Case 10 là cầu nối bắt buộc sang session 02, còn case nhóm chọn là luồng khám phá.

### Phần E: Checkpoint bàn giao

- [ ] Thu hoặc kiểm tra one-pager bản nháp.
- [ ] Thu hoặc kiểm tra rubbric đã chấm.
- [ ] Thu hoặc kiểm tra risk checklist sơ bộ.
- [ ] Thu hoặc kiểm tra first prompt không chứa API key/dữ liệu thật.
- [ ] Thu hoặc kiểm tra Case 10 workflow brief.
- [ ] Ghi nhận nhóm nào chưa setup được công cụ để trợ giảng hỗ trợ trước session 02.

## Sau buổi học

- [ ] Tổng hợp danh sách bài toán ưu tiên của từng nhóm.
- [ ] Tổng hợp lỗi setup n8n, Antigravity IDE, Gemini API.
- [ ] Tổng hợp các lỗi chọn bài toán thường gặp để cập nhật lab nếu cần.
- [ ] Kiểm tra lại thư mục `outputs/screenshots/` nếu có ảnh mới: chỉ giữ ảnh đã kiểm duyệt.
- [ ] Chuẩn bị danh sách nhóm cần hỗ trợ đầu giờ session 02.
