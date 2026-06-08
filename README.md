---
mo-ta: tai lieu chi dan hoc vien va cau truc repo student-kit
trang-thai: active
phien-ban: v2.1
created-at: 2026-05-17 13:37 +07:00
updated-at: 2026-05-29 20:25 +07:00
---

# VTN AI Builders Bootcamp 2026 - Student Kit

> [!NOTE]
> **LƯU Ý DÀNH CHO AGENTS & LINTERS (AN TOÀN CẤU TRÚC LIÊN KẾT):**
> - Thư mục `05-student-kit` này được thiết kế để đóng gói và bàn giao làm một kho lưu trữ Git độc lập cho học viên.
> - Khi học viên clone hoặc copy ra ngoài repo chính, các thư mục `01-slides`, `02-study-guides`, và `03-practices` sẽ trở thành **thư mục cấp 1 trực thuộc thư mục gốc (root level)** của repo mới.
> - Do đó, toàn bộ các liên kết tương đối đi lên 3 cấp (ví dụ: `../../../02-study-guides/...` bên trong các bài lab) là hoàn toàn chính xác và hoạt động tốt khi học viên chạy độc lập.
> - Các Agents, linter và công cụ phân tích tĩnh trong repo ban tổ chức gốc **tuyệt đối không được sửa đổi** số lượng cấp đi lên (`..`) của các liên kết này, vì việc "sửa lỗi" theo bối cảnh repo ban tổ chức sẽ làm hỏng hoàn toàn tài liệu của học viên sau khi clone.

Chào mừng các bạn học viên đến với khóa học **VTN AI Builders Bootcamp 2026**! 

Đây là kho lưu trữ tài nguyên học tập và thực hành chính thức được thiết kế dành riêng cho học viên. Kho lưu trữ này đã được loại bỏ hoàn toàn các thông tin nội bộ của ban tổ chức để bảo đảm an toàn và bảo mật dữ liệu, tạo ra một không gian làm việc sạch sẽ để các bạn clone trực tiếp về máy cá nhân phục vụ việc thực hành và làm dự án tốt nghiệp Capstone.

## Cấu trúc thư mục Student Kit

Kho tài nguyên này được phân chia thành **3 cấu phần cốt lõi** dưới đây:

### 📂 [01-slides/](01-slides/)
*   **Mục đích:** Chứa toàn bộ các slide bài giảng và trình chiếu chính thức dưới định dạng PDF và PPTX của cả 6 buổi học (từ Session 01 đến Session 06).
*   **Cách sử dụng:** Học viên tải về để theo dõi trực tiếp bài giảng của giảng viên trên lớp hoặc xem lại kiến thức lý thuyết khi tự học dưới máy.

### 📂 [02-study-guides/](02-study-guides/)
*   **Mục đích:** Thư mục chỉ dẫn học tập và cẩm nang dùng chung cho học viên.
*   **Nội dung chính:**
    *   `course-guide.md`: Cẩm nang học tập, thi cử và nghiệm thu dự án Capstone.
    *   `case-studies.md`: Tài liệu mô tả chi tiết 12 trường hợp sử dụng (case studies) giả lập.
    *   `tool-setup.md`: Hướng dẫn cài đặt và cấu hình công cụ thực hành (n8n, Gemini API,...).
    *   `safety-rules.md`: Quy tắc an toàn và bảo mật dữ liệu trong môi trường Viettel Net.
    *   `glossary.md`: Bảng thuật ngữ AI, RAG và Workflow Automation.
    *   `submission-guide.md`: Quy trình đóng gói và nộp bài tập thực hành.

### 📂 [03-practices/](03-practices/)
*   **Mục đích:** Không gian thực hành Lab và làm bài tập nhóm.
*   **Nội dung chính:**
    *   Phân bổ các bài thực hành theo ngày: `day-01/` (Session 01, 02), `day-02/` (Session 03, 04), và `day-03/` (Session 05, 06).
    *   Mỗi buổi học đều chứa: `README.md` (mục tiêu đầu ra), `lab.md` (hướng dẫn chi tiết từng bước), `checklist.md` (bảng tự kiểm tra chất lượng sản phẩm), cùng với các biểu mẫu `templates/` và dữ liệu giả lập `synthetic-data/`.
    *   `practice-map.md`: Bản đồ luồng thực hành chi tiết của toàn khóa học.

---

## Hướng dẫn bắt đầu nhanh dành cho học viên

Để bắt đầu học tập và thực hành, vui lòng thực hiện các bước sau:

### Bước 1: Clone kho lưu trữ này về máy cá nhân
Sử dụng Git để tải toàn bộ mã nguồn student-kit về máy:
```bash
git clone <URL_REPO_STUDENT_KIT>
```

### Bước 2: Đọc cẩm nang cài đặt và chuẩn bị môi trường
Mở tệp tin **[02-study-guides/tool-setup.md](02-study-guides/tool-setup.md)** để bắt đầu thiết lập:
*   Đăng ký tài khoản và cài đặt môi trường **n8n** (cục bộ hoặc đám mây).
*   Cấu hình **Gemini API Key** theo hướng dẫn của ban tổ chức.
*   Đảm bảo môi trường chạy thử nghiệm đã thông suốt.

### Bước 3: Nghiên cứu lộ trình học và cách làm Capstone
Mở tệp tin **[02-study-guides/course-guide.md](02-study-guides/course-guide.md)** để nắm bắt:
*   Mục tiêu đầu ra của từng buổi học.
*   Quy chế chấm điểm dự án Capstone tốt nghiệp và thang điểm rubric 100 điểm.
*   Yêu cầu về **Bộ đóng gói triển khai (Implementation Kit)** gồm 7 hồ sơ bắt buộc của nhóm.

---

## Quy tắc an toàn dữ liệu và bảo mật (Bắt buộc)

Trong suốt quá trình thực hành và làm bài tập nhóm, học viên **tuyệt đối không được phép**:
1. Đưa các thông tin nghiệp vụ thật, dữ liệu hệ thống thật của Viettel Net vào các tệp tin trong repo.
2. Lưu trữ các token, mật khẩu, hoặc API Key thật trực tiếp trong các tệp tin mã nguồn (luôn sử dụng biến môi trường hoặc cấu hình an toàn).
3. Đưa các tệp tin log thật của hệ thống NOC, dữ liệu thông tin cá nhân (PII) thật lên các nhánh Git công khai.
4. Mọi thông tin mô phỏng chỉ được sử dụng dữ liệu tổng hợp hoặc giả lập do ban tổ chức cung cấp sẵn trong thư mục `synthetic-data/`.

*Chi tiết vui lòng xem tại **[02-study-guides/safety-rules.md](02-study-guides/safety-rules.md)**.*
