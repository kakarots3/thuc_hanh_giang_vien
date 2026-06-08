---
mo-ta: checklist chuan bi giang day session 03 dong goi Agent Skill
trang-thai: active
phien-ban: v3.0
created-at: 2026-05-17 13:37 +07:00
updated-at: 2026-05-27 01:00 +07:00
---

# Checklist chuẩn bị giảng dạy session 03

## CP0: trước buổi học (chuẩn bị cơ sở hạ tầng)

- [ ] Đọc [session guide v2.0](../../../02-instructor-notes/day-02/session-03-ai-agent-design-session-guide.md)
- [ ] Slide session 03 đã sẵn sàng
- [ ] Dữ liệu mô phỏng đã kiểm tra: 4 hợp đồng (.docx + .txt) + contracts-index.csv
- [ ] Templates mới đã kiểm tra: SKILL.md, skill.json, test-cases.md
- [ ] Schemas và kb đã kiểm tra: contract-term.schema.json, clause-library.md, red-flag-rules.md
- [ ] Scripts đã kiểm tra: intake.py, validator.py, router.py (chạy thử trên 4 hợp đồng)
- [ ] Colab checkpoint stubs đã tạo: checkpoint-step-a1 đến checkpoint-step-d4
- [ ] Antigravity IDE hoặc Claude Code hoạt động ổn định
- [ ] Gemini API hoặc mô hình thay thế đã cấu hình
- [ ] Ảnh thị phạm trong outputs/screenshots/ đã kiểm duyệt (không chứa dữ liệu thật)
- [ ] RACI đã cập nhật trong `00-admin/raci.md`

## CP1: phần A — SKILL.md và skill.json (sau 45 phút)

**SLI kiểm tra:**

- [ ] Nhóm có cấu trúc thư mục `contract-term-extractor/` đúng mẫu (SKILL.md, skill.json, schemas/, kb/, scripts/)
- [ ] 4 hợp đồng mô phỏng đã sao chép vào `data/contracts/`
- [ ] `SKILL.md` có đủ 6 phần: persona, triggers, execution workflow, output format, boundaries, safety
- [ ] `skill.json` có đủ: name, version, triggers, permissions, required_files, quality_gates
- [ ] Phân vai nhóm rõ ràng: product owner, agent builder, knowledge engineer

**Nhóm bị kẹt?** Cấp checkpoint-step-a2.ipynb → tiếp tục từ phần B.

## CP2: phần B — schemas và kho tri thức (sau 105 phút, cộng dồn)

**SLI kiểm tra:**

- [ ] `contract-term.schema.json` có đủ 10+ trường bắt buộc với kiểu dữ liệu rõ
- [ ] `clause-library.md` có ít nhất 8 điều khoản mẫu với mức rủi ro
- [ ] `red-flag-rules.md` có ít nhất 5 rule cảnh báo, mỗi rule có điều kiện + hành động
- [ ] Chạy thử SKILL.md trên contract-001 thành công, JSON output khớp schema
- [ ] Self-check phát hiện được lỗi trong JSON output (nếu có)

**Nhóm bị kẹt?** Cấp checkpoint-step-b4.ipynb → tiếp tục từ phần C.

## CP3: phần C — scripts thi hành (sau 165 phút, cộng dồn)

**SLI kiểm tra:**

- [ ] `intake.py` chạy thành công trên 4 hợp đồng, trả kết quả kiểm tra đúng
- [ ] `validator.py` fuzzy match source_evidence, hiệu chỉnh confidence chính xác
- [ ] `router.py` ghi log CSV, định tuyến AUTO/HITL/REJECT đúng, tạo báo cáo cờ đỏ
- [ ] contract-003-risky bật needs_human_review=true qua router
- [ ] Chạy end-to-end: intake → extraction → validator → router cho contract-001 và contract-003

**Nhóm bị kẹt?** Cấp checkpoint-step-c3.ipynb → tiếp tục từ phần D.

## CP4: phần D — test chéo và đóng gói (sau 240 phút, cuối buổi)

**SLI nghiệm thu:**

- [ ] Bộ test có đúng 14 ca: 4 bình thường + 2 thiếu + 2 mâu thuẫn + 2 cờ đỏ + 1 OCR + 1 false negative + 2 telecom SLA
- [ ] Test pass rate >= 75% (>= 11/14 PASS)
- [ ] 100% ca thiếu/mâu thuẫn/cờ đỏ bật needs_human_review=true
- [ ] 100% kết quả trích xuất có source_evidence
- [ ] `execution-log.csv` có đủ 4 dòng, không chứa dữ liệu thật
- [ ] Cross-team validation: tối thiểu 1 nhóm khác chạy được Skill
- [ ] SKILL.md đủ rõ để người ngoài nhóm hiểu và thực thi

**Nhóm nhanh?** Giao bài tập nâng cao: hợp đồng song ngữ, test tấn công prompt injection, hoặc trao đổi SKILL.md không kèm scripts.

## Sau buổi học

- [ ] Thu bài nộp từ các nhóm (Agent Skill Package)
- [ ] Nghiệm thu SLI/SLO: kiểm tra test pass rate, HITL coverage, cross-team
- [ ] Security audit: scan outputs cho PII/API key/dữ liệu thật
- [ ] Tổng hợp lỗi thường gặp → cập nhật lab.md
- [ ] Đồng bộ repo
- [ ] Chuẩn bị đầu vào cho session 04 (Knowledge Base/RAG)
