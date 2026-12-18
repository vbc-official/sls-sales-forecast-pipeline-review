---
name: sls-sales-forecast-pipeline-review
description: >-
  Kích hoạt khi: Cuối tháng hoặc cuối quý thường xuyên xảy ra tình trạng 'vỡ kế hoạch' bất ngờ dù đầu tháng báo cáo Pipeline rất dồi dào. Chuẩn hóa quy trình họp rà soát Pipeline hàng tuần (Pipeline Review) và phương pháp lập dự báo doanh số (Sales Forecasting) theo các hạng mục Commit, Best Case, Pipeline nhằm giúp ban lãnh đạo ra quyết định tài chính và nhân sự chính xác. Đầu ra: Mẫu bảng Dashboard Dự báo doanh số theo 4 nhóm (Closed, Commit, Best Case, Pipeline).
---

# Họp rà soát Pipeline và dự báo doanh số bán hàng chính xác

> **Nhóm chuyên môn:** Bán hàng B2B/B2C, CRM & Chăm sóc Khách hàng | **Repository:** `vbc-official/sls-sales-forecast-pipeline-review`

## 1. Khi nào kích hoạt
- Cuối tháng hoặc cuối quý thường xuyên xảy ra tình trạng 'vỡ kế hoạch' bất ngờ dù đầu tháng báo cáo Pipeline rất dồi dào.
- Cuộc họp Sales hàng tuần biến thành buổi đọc báo cáo trạng thái buồn tẻ thay vì giải quyết điểm nghẽn cho các deal lớn.
- Ban lãnh đạo cần con số dự báo doanh thu tin cậy (sai số <= 10-15%) để cân đối dòng tiền, tồn kho hoặc tuyển dụng.

## 2. Căn cứ pháp lý & Chuẩn nghiệp vụ
- Phương pháp phân loại Forecast 4 giỏ: Closed (Đã chốt) - Commit (Cam kết chắc chắn >= 90%) - Best Case (Khả quan 50-80%) - Pipeline (Cơ hội đang mở).
- Tỷ lệ bao phủ Pipeline (Pipeline Coverage Ratio): Tổng giá trị Pipeline mở chia cho Chỉ tiêu doanh số còn lại phải đạt.
- Kỹ thuật kiểm tra sức khỏe Deal (Deal Inspection) dựa trên bằng chứng MEDDIC và ngày chốt dự kiến (Close Date).

## 3. Dữ liệu đầu vào cần thu thập
| Thông tin cần có | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Chỉ tiêu doanh số kỳ (Quota)** | Mục tiêu doanh thu tháng/quý của từng cá nhân và toàn đội, trừ đi phần đã thực thu/đã ký. |
| **Dữ liệu Pipeline hiện tại trên CRM** | Danh sách toàn bộ Deal đang mở, giá trị, giai đoạn, ngày dự kiến chốt và ngày cập nhật gần nhất. |
| **Tỷ lệ thắng lịch sử (Historical Win Rate)** | Tỷ lệ chuyển đổi thực tế từ từng giai đoạn Pipeline trong 2-4 quý gần nhất. |
| **Chu kỳ bán hàng trung bình** | Số ngày trung bình từ lúc mở Deal đến lúc Closed-Won để đánh giá tính khả thi của ngày chốt dự kiến. |

## 4. Quy trình thực hiện từng bước
### Bước 1: Làm sạch dữ liệu CRM trước cuộc họp 24 giờ (Pipeline Hygiene)
  - Yêu cầu toàn bộ Sales cập nhật trạng thái, ngày chốt dự kiến (Close Date) và bước tiếp theo trước buổi họp; không dùng thời gian họp để nghe đọc lại những gì đã có trên CRM.
  - Loại bỏ hoặc đẩy lùi các Deal có ngày chốt dự kiến đã quá hạn (Overdue Close Date) hoặc không có tương tác quá 14-21 ngày.

### Bước 2: Phân loại các Deal vào giỏ Dự báo (Forecast Categories)
  - Xếp vào nhóm Commit những Deal đã thống nhất giải pháp, đã gặp người duyệt chi và đang ở bước rà soát hợp đồng/lịch thanh toán.
  - Xếp vào nhóm Best Case những Deal đã gửi báo giá và có tín hiệu tích cực nhưng vẫn còn 1-2 rủi ro chưa giải quyết xong.

### Bước 3: Tính toán Tỷ lệ bao phủ Pipeline (Pipeline Coverage)
  - Tính khoảng trống chỉ tiêu (Gap to Quota) = Mục tiêu - (Đã chốt + Commit).
  - Kiểm tra tỷ lệ bao phủ Pipeline cho phần còn thiếu; nếu tỷ lệ < 3x (với tỷ lệ thắng 25-33%), lập tức kích hoạt chiến dịch tạo Lead/Prospecting bổ sung.

### Bước 4: Điều hành cuộc họp Pipeline Review 45 phút tập trung vào hành động
  - Dành 10 phút đầu rà soát tổng quan các chỉ số phễu và tỷ lệ bao phủ.
  - Dành 35 phút còn lại kiểm tra sâu (Deep Dive) 3-5 Deal lớn nhất hoặc có rủi ro cao nhất (trượt ngày chốt > 2 lần, chưa rõ Economic Buyer) và giao hành động hỗ trợ cụ thể từ quản lý.

### Bước 5: Đối chiếu sai số dự báo (Forecast Accuracy) cuối kỳ
  - So sánh con số Commit đầu tháng/giữa tháng với doanh số thực tế đạt được vào cuối kỳ.
  - Phân tích nguyên nhân các Deal Commit bị trượt để điều chỉnh lại tiêu chí đánh giá ở kỳ sau.

## 5. Công thức & Quy tắc kiểm soát
- Công thức Pipeline Coverage tối thiểu = 1 / Tỷ lệ thắng trung bình (Ví dụ: Tỷ lệ thắng 25% thì cần Pipeline Coverage tối thiểu 4x mục tiêu còn lại).
- Quy tắc 2 lần trượt ngày chốt (Two-Push Rule): Bất kỳ Deal nào bị dời Close Date quá 2 lần phải bị hạ bậc khỏi nhóm Commit và bị kiểm tra lại toàn bộ MEDDIC.
- Mục tiêu sai số dự báo (Forecast Variance): <= 10% đối với nhóm Commit khi bước vào 2 tuần cuối của tháng/quý.

## 6. Lỗi thường gặp & Checklist nghiệm thu
### Lỗi thực tế cần tránh
- [!] Sales giữ nguyên ngày chốt dự kiến là ngày cuối tháng mặc dù mới chỉ gọi điện lần đầu và chu kỳ bán trung bình là 45 ngày.
- [!] Quản lý chỉ hỏi 'Tháng này em chốt được bao nhiêu?' rồi tin vào con số cảm tính mà không kiểm tra bằng chứng từng Deal.
- [!] Dùng cuộc họp Pipeline Review để chỉ trích cá nhân thay vì cùng tháo gỡ vướng mắc cho thương vụ.

### Checklist đầu ra bắt buộc
- [ ] Mẫu bảng Dashboard Dự báo doanh số theo 4 nhóm (Closed, Commit, Best Case, Pipeline).
- [ ] Chương trình họp Pipeline Review 45 phút hàng tuần (Agenda & Deal Inspection Questions).
- [ ] Bộ quy tắc vệ sinh Pipeline (Pipeline Hygiene Checklist) trước mỗi buổi họp.
- [ ] Bảng theo dõi Độ chính xác dự báo (Forecast Accuracy) theo từng tháng/quý.
