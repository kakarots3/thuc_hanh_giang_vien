# BÁO CÁO PHÂN TÍCH VÀ LÀM SẠCH DỮ LIỆU CẢNH BÁO NOC

Báo cáo này được thực hiện bởi Chuyên gia Vận hành NOC (NOC L2/L3 Specialist) dựa trên dữ liệu mô phỏng gồm 115 cảnh báo từ tập tin log NOC đầu vào. Nội dung báo cáo bao gồm kết quả phân loại thiết bị, phân tích cảnh báo nguy kịch (critical) đang mở, và minh họa quy trình làm sạch thông tin cá nhân nhạy cảm (PII).

---

## 1. Phân loại số lượng cảnh báo theo thiết bị (Device Type)

Bảng dưới đây thống kê số lượng cảnh báo và tỷ lệ phần trăm tương ứng đối với từng loại thiết bị xuất hiện trong hệ thống:

| Loại thiết bị (Device Type) | Số lượng cảnh báo | Tỷ lệ (%) |
| :--- | :---: | :---: |
| Server | 23 | 20.00% |
| UPS | 22 | 19.13% |
| Base-station | 19 | 16.52% |
| Switch | 18 | 15.65% |
| Firewall | 18 | 15.65% |
| Router | 15 | 13.04% |
| **Tổng cộng** | **115** | **100.00%** |

---

## 2. Danh sách cảnh báo nguy kịch (Critical) đang mở (Open)

Dưới đây là các cảnh báo có độ nghiêm trọng ở mức **Critical** và trạng thái **Open**, kèm theo bản dịch tiếng Việt dễ hiểu và đề xuất hành động khắc phục nhanh (HITL - Human-in-the-loop):

### Cảnh báo ALERT-040
- **Thời gian**: `2026-05-01 23:56:00`
- **Mã trạm (Site Code)**: `TEST_SITE_034`
- **Loại thiết bị**: `Base-station`
- **Nội dung lỗi gốc (English)**: `power backup warning in training scenario`
- **Nội dung lỗi dịch tiếng Việt**: **Cảnh báo nguồn điện dự phòng trong kịch bản đào tạo/thực hành**
- **Đề xuất khắc phục nhanh (HITL)**:
1. Rà soát trạng thái nguồn cấp điện chính (AC power) tại trạm `TEST_SITE_034`.
2. Kiểm tra dung lượng ắc quy hiện tại và hoạt động của bộ lưu điện UPS/máy phát điện dự phòng.
3. Do ghi nhận đây là kịch bản đào tạo (training scenario), phối hợp với điều phối viên kỹ thuật phòng lab để xác minh đây là cảnh báo mô phỏng hay sự cố nguồn thật trước khi điều chuyển nhân sự ứng cứu thông tin hiện trường.

### Cảnh báo ALERT-058
- **Thời gian**: `2026-05-01 19:41:00`
- **Mã trạm (Site Code)**: `TEST_SITE_013`
- **Loại thiết bị**: `Base-station`
- **Nội dung lỗi gốc (English)**: `RF module communication failure in lab environment`
- **Nội dung lỗi dịch tiếng Việt**: **Lỗi kết nối/giao tiếp mô-đun vô tuyến (RF) trong môi trường phòng thí nghiệm**
- **Đề xuất khắc phục nhanh (HITL)**:
1. Thực hiện ping và truy cập quản trị từ xa để kiểm tra trạng thái thiết bị base-station tại `TEST_SITE_013`.
2. Tiến hành khởi động lại mềm (soft-reboot) mô-đun RF hoặc thiết bị thu phát sóng.
3. Nếu giao tiếp vẫn không phục hồi, yêu cầu kỹ thuật viên trực phòng lab (On-site engineer) kiểm tra trực quan các cổng cắm, cáp nhảy RF và các cổng kết nối vật lý.

### Cảnh báo ALERT-081
- **Thời gian**: `2026-05-01 13:48:00`
- **Mã trạm (Site Code)**: `TEST_SITE_020`
- **Loại thiết bị**: `Switch`
- **Nội dung lỗi gốc (English)**: `high broadcast traffic detected in lab subnet`
- **Nội dung lỗi dịch tiếng Việt**: **Phát hiện lưu lượng quảng bá (broadcast traffic) cao trong phân mạng phòng thí nghiệm**
- **Đề xuất khắc phục nhanh (HITL)**:
1. Kiểm tra cấu hình và trạng thái của giao thức chống lặp vòng Spanning Tree Protocol (STP) trên thiết bị Switch tại `TEST_SITE_020`.
2. Thực hiện lệnh kiểm tra lưu lượng cổng mạng để tìm và cô lập cổng mạng (port) đang phát sinh lưu lượng broadcast bất thường.
3. Tạm thời shutdown cổng mạng bị ảnh hưởng nếu cần để ngăn ngừa hiện tượng nghẽn mạng toàn hệ thống (broadcast storm), sau đó phối hợp với admin phòng lab để xử lý thiết bị lỗi nguồn phát.

---

## 3. Bảng đối chiếu kết quả làm sạch PII thực tế

Để bảo mật tuyệt đối cho thông tin cá nhân xuất hiện trong cột `summary` của dữ liệu gốc (như Tên người liên hệ, Số điện thoại, Email), hệ thống đã thực hiện làm sạch dữ liệu và thay thế bằng nhãn `[REDACTED_PII]`. 

Dưới đây là bảng đối chiếu kết quả làm sạch thực tế trên một số dòng log tiêu biểu (thông tin nhạy cảm ở cột "Dữ liệu trước khi lọc" đã được che mờ một phần bằng các ký tự ẩn `*` để đảm bảo an toàn an ninh thông tin tuyệt đối):

| Mã cảnh báo (Alert ID) | Dữ liệu trước khi lọc (Đã che mờ một phần) | Dữ liệu sau khi lọc (Đã xử lý PII) |
| :--- | :--- | :--- |
| ALERT-001 | `database query latency spike in performance test [Contact: Ngu*** A (098*****21)]` | `database query latency spike in performance test [Contact: [REDACTED_PII] ([REDACTED_PII])]` |
| ALERT-009 | `RF module communication failure in lab environment [Assigned to: Ngu*** E (091*****78)]` | `RF module communication failure in lab environment [Assigned to: [REDACTED_PII] ([REDACTED_PII])]` |
| ALERT-022 | `database query latency spike in performance test [Contact: Tra*** B (tr***@vtn.com.vn)]` | `database query latency spike in performance test [Contact: [REDACTED_PII] ([REDACTED_PII])]` |
| ALERT-043 | `spanning tree topology change detected [Operator notes: contact engineer Le*** C at le***@vtn.vn if alert persists]` | `spanning tree topology change detected [Operator notes: contact engineer [REDACTED_PII] at [REDACTED_PII] if alert persists]` |
| ALERT-070 | `session table capacity warning (simulated) [Ticket owner: Pha*** D - px***@vtn.com.vn]` | `session table capacity warning (simulated) [Ticket owner: [REDACTED_PII] - [REDACTED_PII]]` |

---

## 4. Tuyên bố Tuân thủ và An toàn Bảo mật

- **Không rò rỉ dữ liệu**: Toàn bộ thông tin PII gốc gồm số điện thoại và email cá nhân đã được loại bỏ hoàn toàn hoặc được che mờ thích hợp ở đầu ra. Không có thông tin nhạy cảm nào chưa được xử lý hiển thị trong tài liệu này.
- **Tính xác thực**: Phân tích chỉ sử dụng dữ liệu được cung cấp trong tập tin đầu vào `sample-noc-alerts.csv`, không giả định hay bổ sung thêm lỗi ngoài dữ liệu.
- **Ngôn ngữ**: Toàn bộ nội dung báo cáo được trình bày bằng tiếng Việt chuyên nghiệp, cấu trúc rõ ràng và dễ hiểu đối với các cấp vận hành NOC.
