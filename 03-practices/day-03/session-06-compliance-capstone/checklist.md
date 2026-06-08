---
mo-ta: "Danh sach kiem tra va chuan bi giang day buoi 06 compliance capstone"
trang-thai: active
phien-ban: v2.0
created-at: "2026-05-17 13:37 +07:00"
updated-at: "2026-05-27 19:00 +07:00"
---

# Checklist chuẩn bị giảng dạy buổi 06: Compliance & Capstone

---

## 1. Trước buổi học: Preparation

> [!IMPORTANT]
> **KIỂM TRA BẢO MẬT & LIÊN KẾT:** Đảm bảo không có đường dẫn tuyệt đối cục bộ (`file:///...`). Tất cả liên kết phải dùng **relative path**.

- [ ] **Slide:** Đảm bảo slide lý thuyết đã sẵn sàng.
- [ ] **Lab guide:** Rà soát [lab.md](lab.md) (phiên bản v2.0 skill-based, Part A-D).
- [ ] **Dữ liệu kiểm thử:** Kiểm tra [edge-cases-sample.txt](synthetic-data/edge-cases-sample.txt) và [prompt-injection-attacks.txt](synthetic-data/prompt-injection-attacks.txt).
- [ ] **Templates + Checkpoints:** Kiểm tra 7 templates trong [templates/](templates/) và checkpoint files trong [checkpoints/](templates/checkpoints/).
- [ ] **Học viên mang theo:** Mã nguồn anonymizer.py từ session-05.
- [ ] **Hạ tầng Ollama:** Mô hình đã tải, server chạy tốt.
- [ ] **Rubric:** Chuẩn bị bộ rubric chấm Capstone.
- [ ] **References:** Kiểm tra [anonymizer-solution.py](references/anonymizer-solution.py) và [anonymizer-solution-gemini.py](references/anonymizer-solution-gemini.py).

---

## 2. Trong buổi học: Execution

**CP0 (phút 0-15):** Khởi động — phân nhóm, xác nhận anonymizer sẵn sàng
- [ ] Mỗi nhóm có anonymizer.py từ session-05
- [ ] Ollama chạy trên máy mỗi nhóm
- [ ] SLI check: 100% nhóm có anonymizer chạy được

**CP1 (phút 15-75):** Part A — Thiết kế Test Cases + chạy test pass đầu
- [ ] test-cases-specification.md điền đầy đủ 10 ca kiểm thử
- [ ] Chạy test pass đầu tiên trên pii-sample-01 và pii-sample-02-tricky
- [ ] Ghi nhận kết quả PASS/FAIL
- [ ] SLI check: test cases bao phủ 4 nhóm tình huống

**CP2 (phút 75-135):** Part B — Compliance Check + Injection Defense
- [ ] compliance-checklist.md đánh giá xong
- [ ] 3 kịch bản injection chạy thử
- [ ] System Prompt Hardening áp dụng
- [ ] Chạy lại injection → 3/3 blocked
- [ ] SLI check: 3/3 injection blocked, compliance checklist hoàn thành

**CP3 (phút 135-195):** Part C — E2E Testing + Bug Fixing
- [ ] edge-cases-sample.txt chạy qua anonymizer
- [ ] Kiểm tra false positive ("Hoa", "Hồng")
- [ ] execution-log.csv sạch PII
- [ ] 10/10 test cases PASS
- [ ] Cross-team validation hoàn tất
- [ ] SLI check: 10/10 PASS, 0 PII in logs, cross-team validated

**CP4 (phút 195-240):** Part D — Implementation Kit + Capstone
- [ ] 7/7 templates điền đầy đủ
- [ ] Capstone slide hoàn chỉnh
- [ ] Demo 3 phút trước lớp
- [ ] SLI check: 7/7 templates, Capstone delivered

---

## 3. Sau buổi học: Evaluation

- [ ] Thu bài: session-06-capstone-handover-[TenNhom].zip (source code + Implementation Kit + slides)
- [ ] Nghiệm thu SLI/SLO: 10/10 tests, 3/3 injection, PII-free logs, 7/7 templates
- [ ] Security audit: scan outputs cho PII thật, API key
- [ ] Tổng hợp lỗi → cập nhật lab.md trouble cards
- [ ] Công bố điểm Capstone
- [ ] Đồng bộ repo
