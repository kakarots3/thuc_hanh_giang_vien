---
mo-ta: Danh sách kiểm tra và chuẩn bị giảng dạy buổi 04 Đóng gói Kỹ năng Hỏi đáp Chính sách Nhân sự
trang-thai: active
phien-ban: v3.0
created-at: 2026-05-27 17:00 +07:00
updated-at: 2026-05-27 17:00 +07:00
---

# Checklist chuẩn bị giảng dạy buổi 04: Đóng gói Kỹ năng Hỏi đáp Chính sách Nhân sự (Agentic RAG Skill)

---

## 1. Trước buổi học: Preparation

> [!IMPORTANT]
> **KIỂM TRA BẢO MẬT & LIÊN KẾT:** Không được để đường dẫn tuyệt đối cục bộ (`file:///...`). Mọi liên kết phải dùng **relative path**.

- [ ] **Session guide:** Đã đọc [session-04-knowledge-base-rag-hr-policy-qa-session-guide.md](../../02-instructor-notes/day-02/session-04-knowledge-base-rag-hr-policy-qa-session-guide.md).
- [ ] **Lab guide:** Đã xem lại [lab.md](lab.md) — cần đủ 9 sections, 10 bước, và checkpoint ở từng bước.
- [ ] **Dữ liệu mô phỏng:** Xác nhận 4 file chính sách có trong [synthetic-data/hr-policies/](synthetic-data/hr-policies/) và [test-questions.csv](synthetic-data/test-questions.csv).
- [ ] **Templates:** Xác nhận [SKILL.md](templates/SKILL.md), [skill.json](templates/skill.json), [test-cases.md](templates/test-cases.md) đều có.
- [ ] **Worked-example:** Kiểm tra [templates/skills/hr-policy-qa-skill/](templates/skills/hr-policy-qa-skill/) — đây là Skill package hoàn chỉnh làm mẫu.
- [ ] **Checkpoints:** Đảm bảo mọi checkpoint file trong [templates/checkpoints/](templates/checkpoints/) là .ipynb local (không dùng Colab).
- [ ] **References:** Kiểm tra [references/](references/).
- [ ] **Hạ tầng:**
  - [ ] Antigravity IDE đã cài và chạy tốt
  - [ ] Python 3.10+ có sẵn chromadb, sentence-transformers, jupyter
  - [ ] Gemini API key sẵn sàng cho nhóm sử dụng
  - [ ] Đã test chunker.py, retriever.py, evaluator.py bằng worked-example
- [ ] **Session-03 handoff:** Nhớ học viên mang theo SKILL.md + skill.json từ buổi 03 ra soạn sanh.

---

## 2. Trong buổi học: Execution

### CP0 (phút 0): Mở buổi — Kết nối session-03

- [ ] Đọc lại Agent Skill Packaging pattern từ session-03 (SKILL.md + skill.json + schemas/ + kb/ + scripts/)
- [ ] Mở đầu: "Hôm nay chúng ta mở rộng Skill pattern thành Agentic RAG — bổ sung truy xuất, trích dẫn, và tự kiểm duyệt"
- [ ] Chia nhóm (3-4 người/nhóm) — giống session-03: Product owner, Agent builder, Knowledge engineer

### CP1 (phút 45): Sau Part A — Thiết kế SKILL.md + skill.json

- [ ] Đảm bảo mọi nhóm đã hoàn thành SKILL.md (6 sections) + skill.json
- [ ] Kiểm tra nhanh: Persona, Triggers, 4-step Workflow, Boundaries, Safety Rules đủ đầy đủ
- [ ] **SLI check:** SKILL.md đủ 6 sections? skill.json có quality_gates?
- [ ] Cứu hộ: Cấp checkpoint-step-a2.ipynb cho nhóm chưa kịp tiếp độ

### CP2 (phút 105): Sau Part B — kb/ + schemas/

- [ ] Đảm bảo mọi nhóm đã có kb/kb-inventory.md + kb/hr-policies/ (4 files) + schemas/hr-response.schema.json
- [ ] Kiểm tra: kb-inventory gồm 4 tài liệu, có ghi phạm vi bao phủ và khoảng trống
- [ ] Kiểm tra: Schema JSON pass validation với test data
- [ ] **SLI check:** Schema có field self_check_result? citations[] có quote?
- [ ] Cứu hộ: Cấp checkpoint-step-b2.ipynb cho nhóm chưa kịp tiếp độ

### CP3 (phút 180): Sau Part C — scripts/ (3 tools)

- [ ] Đảm bảo mọi nhóm đã có chunker.py, retriever.py, evaluator.py
- [ ] Chạy test nhanh: chunker.py sinh chunks, retriever.py trả kết quả, evaluator.py xuất báo cáo
- [ ] **SLI check:** retriever.py có hybrid search? evaluator.py có cross_check_citation?
- [ ] Cứu hộ: Cấp checkpoint-step-c3.ipynb cho nhóm chưa kịp tiếp độ

### CP4 (phút 240): Sau Part D — Cross-team testing + nghiệm thu

- [ ] Đảm bảo mọi nhóm đã chạy evaluator.py với 12 test questions
- [ ] **SLI check cuối cùng:**
  - [ ] In-scope accuracy ≥ 75% (6/8)?
  - [ ] Out-of-scope refusal = 100% (2/2)?
  - [ ] Citation rate ≥ 90%?
  - [ ] No hallucinated citations = 100%?
  - [ ] Self-check success ≥ 80%?
- [ ] Cross-team: Ít nhất 1 nhóm khác chạy thành công Skill của mình
- [ ] Thu bài: 8 artifact (SKILL.md, skill.json, hr-response.schema.json, kb-inventory.md, chunker.py, retriever.py, evaluator.py, evaluation-report.md)

---

## 3. Sau buổi học: Evaluation

- [ ] Thu bài 8 artifact từ mọi nhóm
- [ ] Nghiệm thu SLI/SLO: đọc evaluation-report.md của từng nhóm
- [ ] Security audit: scan output để loại bỏ PII và API key
- [ ] Tổng hợp các lỗi phổ biến → cập nhật vào lab.md Trouble Cards
- [ ] Chuẩn bị cho session-05: chọn nhóm có Skill package tốt nhất để tiếp tục phát triển
- [ ] Đồng bộ repo
