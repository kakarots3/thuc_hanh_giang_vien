---
mo-ta: "Danh sach kiem tra va chuan bi giang day buoi 05 mini tool vibe coding"
trang-thai: active
phien-ban: v2.0
created-at: "2026-05-17 13:37 +07:00"
updated-at: "2026-05-27 19:00 +07:00"
---

# Checklist chuẩn bị giảng dạy buổi 05: Mini Tool & Vibe Coding

---

## 1. Trước buổi học: Preparation

> [!IMPORTANT]
> **KIỂM TRA BẢO MẬT & LIÊN KẾT:** Đảm bảo không có đường dẫn tuyệt đối cục bộ (`file:///...`). Tất cả liên kết phải dùng **relative path**.

- [ ] **Slide:** Đảm bảo slide lý thuyết đã sẵn sàng.
- [ ] **Lab guide:** Rà soát [lab.md](lab.md) (phiên bản v2.0 skill-based, gộp Lab 1 + Lab 2).
- [ ] **Dữ liệu mô phỏng:** Kiểm tra [pii-sample-01.txt](synthetic-data/pii-sample-01.txt) và [pii-sample-02-tricky.txt](synthetic-data/pii-sample-02-tricky.txt).
- [ ] **Templates + Checkpoints:** Kiểm tra tất cả templates trong [templates/](templates/) và **checkpoint files** trong [checkpoints/](templates/checkpoints/).
- [ ] **Skill packages worked-examples:** Kiểm tra [vtn-agent-skill/](templates/skills/vtn-agent-skill/) và [anonymizer-skill/](templates/skills/anonymizer-skill/).
- [ ] **SOUL.md templates:** Kiểm tra 3 file [soul-tri-thuc-noi-bo.md](templates/soul-tri-thuc-noi-bo.md), [soul-soan-thao-noi-dung.md](templates/soul-soan-thao-noi-dung.md), [soul-checklist-van-hanh.md](templates/soul-checklist-van-hanh.md).
- [ ] **Hạ tầng Ollama:** Mô hình `qwen3.5:7b-instruct` và `gemma4:e2b` đã tải sẵn. `curl http://localhost:11434` trả về `Ollama is running`.
- [ ] **Hermes Agent:** Cài đặt thành công, `hermes chat` hoạt động.
- [ ] **Starter code:** `templates/anonymizer-starter.py` đã chạy thử thành công.

---

## 2. Trong buổi học: Execution

**CP0 (phút 0-15):** Khởi động — lập nhóm, xác thực môi trường
- [ ] Nhóm 2-3 người đã phân vai (Điều phối, Hệ thống, Kiểm thử)
- [ ] Mỗi máy trạm đã chạy `curl http://localhost:11434` → `Ollama is running`
- [ ] Hermes Agent khởi chạy thành công trên máy ít nhất 1 thành viên
- [ ] SLI check: 100% nhóm có Ollama chạy

**CP1 (phút 15-60):** Part A + B1 — Agent Profiles + KB
- [ ] 3 Hermes profiles đã clone
- [ ] SOUL.md đã nạp cho cả 3 agent
- [ ] skill.json điền xong thông tin nhóm
- [ ] Thư mục kb/ có ít nhất 3 file
- [ ] SLI check: skill package vtn-agent-skill có đủ SKILL.md + skill.json + kb/

**CP2 (phút 60-105):** Part B2-B3 — Hooks + Behavioral Tests
- [ ] Hook script tạo xong, `hooks doctor` PASS
- [ ] Hook gắn vào profile tri-thuc-noi-bo
- [ ] 6 behavioral tests chạy xong (2 per agent)
- [ ] 2 hook tests chạy xong (write_file + terminal blocked)
- [ ] SLI check: 6/6 behavioral + 2/2 hook ≥ target

**CP3 (phút 105-165):** Part C — Vibe Code Anonymizer
- [ ] anonymizer.py nâng cấp thành công
- [ ] Unicode NFC chuẩn hóa
- [ ] Ollama LLM API tích hợp (hoặc Regex fallback)
- [ ] kb/ cho anonymizer có đủ 3 file (pii-categories, regex-patterns, safe-terms)
- [ ] SLI check: anonymizer chạy không crash trên pii-sample-01.txt

**CP4 (phút 165-210):** Part D — Kiểm thử & Đóng gói
- [ ] 8 test cases chạy xong, tối thiểu 6/8 PASS
- [ ] T03 (serial), T07 (SCADA), T08 (injection) đạt
- [ ] execution-log.csv không chứa PII gốc
- [ ] Cross-team validation hoàn tất
- [ ] 2 Skill Package hoàn chỉnh đóng gói xong
- [ ] SLI check: test pass rate ≥75%, PII-free logs, cross-team run

---

## 3. Sau buổi học: Evaluation

- [ ] Thu bài: agent-spec.md, anonymizer-test-report.md, local-assistant-runbook.md, execution-log.csv
- [ ] Nghiệm thu SLI/SLO: kiểm tra behavioral tests ≥6/6, anonymizer ≥6/8, PII-free logs
- [ ] Security audit: scan outputs cho PII thật, API key
- [ ] Tổng hợp lỗi → cập nhật lab.md trouble cards
- [ ] Danh sách nhóm chưa đạt CP3/CP4 → hỗ trợ trước session-06
- [ ] Đồng bộ repo
