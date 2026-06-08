---
mo-ta: Phieu mo ta truong hop su dung nhan su gia lap
trang-thai: active
phien-ban: v1.0
created-at: 2026-06-08 11:15 +07:00
updated-at: 2026-06-08 11:15 +07:00
---

# Phiếu mô tả trường hợp sử dụng 01 trang (One-Pager)

## Thông tin chung

| Mục | Nội dung |
| --- | --- |
| Tên nhóm | Nhóm Học Viên Xuất Sắc |
| Tên bài toán | Trợ lý chính sách nhân sự giả lập |
| Người dùng chính | Nhân viên đơn vị (tra cứu chính sách) & Cán bộ nhân sự (giám sát, hỗ trợ) |
| Người chịu trách nhiệm trình bày | Đại diện Nhóm Học Viên |
| Phiên bản | v1.0 |

## Mô tả bài toán

Trong hoạt động vận hành hàng ngày của đơn vị, bộ phận nhân sự thường xuyên phải tiếp nhận và giải đáp thủ công các câu hỏi lặp đi lặp lại từ nhân viên về chính sách nghỉ phép, công tác phí và thủ tục xác nhận công tác. Việc này tiêu tốn nhiều thời gian của cán bộ nhân sự và kéo dài thời gian chờ phản hồi của nhân viên. 

Bài toán đề xuất ứng dụng trợ lý AI giả lập để tự động hóa việc tra cứu và trả lời các thắc mắc này dựa trên cơ sở dữ liệu FAQ chính sách nhân sự giả lập. AI sẽ hỗ trợ đọc hiểu câu hỏi, tìm kiếm thông tin tương ứng trong tài liệu được cung cấp, và tự động soạn thảo câu trả lời ngắn gọn kèm nguồn trích dẫn cụ thể.

## Đầu vào

| Loại đầu vào | Mô tả | Nguồn dữ liệu mô phỏng |
| --- | --- | --- |
| Tài liệu chính sách | FAQ chính sách nhân sự giả lập về các quy định nghỉ phép, công tác phí và xác nhận công tác | `synthetic-data/sample-hr-policy-faq.md` |
| Quy trình nghiệp vụ | Quy trình và các bước phê duyệt nghỉ phép, yêu cầu thanh toán công tác phí giả lập | Nội dung quy trình tích hợp sẵn trong tài liệu FAQ giả lập |
| Câu hỏi người dùng | Câu hỏi bằng ngôn ngữ tự nhiên của nhân viên gửi đến trợ lý | Dữ liệu giả định do nhân viên nhập trực tiếp trên giao diện chat |

## Đầu ra mong muốn

| Đầu ra | Định dạng | Người sử dụng |
| --- | --- | --- |
| Câu trả lời chính sách | Văn bản ngắn gọn, súc tích (Markdown) trích dẫn trực tiếp từ FAQ giả lập | Nhân viên hỏi (giả lập) |
| Nguồn tài liệu đối chiếu | Tên chương/mục và câu trích dẫn nguyên bản từ tài liệu gốc | Nhân viên hỏi (giả lập) |
| Khuyến nghị liên hệ nhân sự | Thông báo hướng dẫn liên hệ cán bộ HR kèm thông tin giả lập nếu câu hỏi vượt ngoài phạm vi | Nhân viên hỏi (giả lập) |
| Nhật ký vận hành (Logs) | Bản ghi gồm: câu hỏi, câu trả lời, phân loại chủ đề, điểm tin cậy và cờ yêu cầu HITL | Cán bộ nhân sự (giám sát hệ thống) |

## Giá trị kỳ vọng

- **Thời gian tiết kiệm dự kiến**: Giảm 70% thời gian phản hồi cho các yêu cầu tra cứu chính sách cơ bản. Nhân viên nhận câu trả lời trong vòng 3 giây thay vì phải chờ cán bộ nhân sự phản hồi thủ công.
- **Lỗi hoặc thiếu sót muốn giảm**: Hạn chế tối đa việc cán bộ nhân sự cung cấp thông tin sai lệch hoặc không nhất quán do nhớ nhầm chính sách.
- **Chỉ số đo hiệu quả**:
  - Tỷ lệ câu hỏi được giải quyết tự động và chính xác (qua kiểm thử): > 85%.
  - Tỷ lệ trích dẫn chính xác tài liệu nguồn: 100% (không tự bịa thông tin).
  - Điểm đánh giá mức độ hài lòng của nhân viên (CSAT giả định): > 4.2 / 5.0.

## Phạm vi bản thử nghiệm tối thiểu (MVP)

- **Chỉ xử lý**:
  - Giải đáp các câu hỏi liên quan trực tiếp đến 3 chủ đề có sẵn trong `sample-hr-policy-faq.md` (Nghỉ phép, Công tác phí, Xác nhận công tác).
  - Nhận diện các câu hỏi tiếng Việt thông dụng và phân loại vào các nhóm chủ đề tương ứng.
  - Trích xuất và hiển thị chính xác nguồn trích dẫn từ tài liệu tri thức giả lập.
- **Chưa xử lý**:
  - Tuyệt đối chưa tích hợp vào các hệ thống nhân sự thật (ERP/HRM thật).
  - Chưa xử lý các tác vụ thực thi như tự động phê duyệt đơn nghỉ phép hay tự động duyệt chi công tác phí.
  - Chưa xử lý các câu hỏi phức tạp mang tính cá nhân hóa cao không có trong tài liệu FAQ.
- **Điều kiện để xem là hoàn thành**:
  - Vượt qua bộ kịch bản kiểm thử gồm 15 câu hỏi mẫu giả lập với tỷ lệ trả lời đúng và trích dẫn chuẩn xác đạt 100%.
  - Hệ thống từ chối trả lời và chuyển hướng thông minh đối với các câu hỏi nằm ngoài phạm vi FAQ.

## Kiểm soát rủi ro

| Rủi ro | Cách kiểm soát |
| --- | --- |
| Dữ liệu thật hoặc nhạy cảm | Chỉ sử dụng dữ liệu chính sách giả lập, tuyệt đối cấm người dùng nhập thông tin cá nhân thật (họ tên, SĐT, mã nhân viên thật). |
| AI trả lời sai / ảo tưởng | Thiết lập nhiệt độ sáng tạo (Temperature) của LLM về 0. Bổ sung dòng cảnh báo miễn trừ trách nhiệm ở cuối mỗi phản hồi. |
| Đầu ra vượt phạm vi | Sử dụng System Prompt làm rào cản an toàn (Guardrail) chặt chẽ: chỉ trả lời dựa vào ngữ cảnh (Context) được cung cấp, nếu không có thông tin phải từ chối. |
| Thiếu truy vết | Ghi nhật ký đầy đủ tất cả các phiên trò chuyện, bao gồm nội dung hỏi, nội dung trả lời, các tham số mô hình và nguồn dữ liệu được sử dụng để truy vết khi cần. |

## Điểm con người duyệt (Human-in-the-loop - HITL)

1. **Duyệt trước khi gửi (Dành cho câu hỏi phức tạp/nhạy cảm)**: Đối với các câu hỏi liên quan đến chế độ đặc biệt hoặc có điểm tin cậy (Confidence Score) của mô hình dưới 0.8, trợ lý AI sẽ không trả lời trực tiếp mà tạo bản nháp câu trả lời và chuyển vào hàng đợi duyệt của cán bộ nhân sự. Cán bộ nhân sự rà soát, chỉnh sửa và phê duyệt trước khi gửi đến nhân viên.
2. **Kiểm duyệt định kỳ**: Cán bộ nhân sự thực hiện kiểm tra ngẫu nhiên ít nhất 10% các câu trả lời tự động hàng tuần để đảm bảo chất lượng phản hồi của trợ lý AI và bổ sung tài liệu FAQ nếu phát hiện thiếu sót tri thức.

## Dữ liệu mô phỏng và bàn giao sang buổi 2

- **Dữ liệu mô phỏng cần chuẩn bị**: File `sample-hr-policy-faq.md` làm cơ sở tri thức giả lập và danh sách 15 câu hỏi kiểm thử tương ứng.
- **Quy tắc định tuyến hoặc phân loại**: Định tuyến câu hỏi vào 4 nhóm: `Nghi_phep`, `Cong_tac_phi`, `Xac_nhan_cong_tac` và `Ngoai_pham_vi`.
- **Điểm con người duyệt**: Trạm phê duyệt thủ công (HITL) được kích hoạt tự động khi câu hỏi được định tuyến vào nhóm `Ngoai_pham_vi` hoặc điểm tin cậy phân loại < 0.8.
- **Trường nhật ký vận hành cần ghi**: `request_id`, `timestamp`, `user_question`, `predicted_category`, `confidence_score`, `generated_answer`, `citation_source`, `hitl_triggered_flag`.
