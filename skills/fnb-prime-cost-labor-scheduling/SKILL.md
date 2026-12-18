---
name: fnb-prime-cost-labor-scheduling
description: >-
  Kích hoạt khi: Tổng chi phí nguyên liệu và tiền lương nhân viên đang vượt quá 65% doanh thu, làm teo tóp lợi nhuận dù quán vẫn đông khách. Thiết lập hệ thống đo lường và kiểm soát chỉ số Prime Cost (tổng giá vốn hàng bán và chi phí nhân sự), đồng thời xây dựng lịch xếp ca thông minh theo biểu đồ doanh thu từng giờ để tối ưu năng suất lao động mà vẫn đảm bảo chất lượng phục vụ. Đầu ra: Bảng tính theo dõi Prime Cost theo tuần và tháng (tách rõ COGS % và Labor %).
---

# Kiểm soát Prime Cost (COGS + Nhân sự) và xếp ca linh hoạt theo giờ cao điểm

> **Nhóm chuyên môn:** F&B, Nhà hàng, Khách sạn & Du lịch | **Repository:** `vbc-official/fnb-prime-cost-labor-scheduling`

## 1. Khi nào kích hoạt
- Tổng chi phí nguyên liệu và tiền lương nhân viên đang vượt quá 65% doanh thu, làm teo tóp lợi nhuận dù quán vẫn đông khách.
- Quán gặp tình trạng giờ thấp điểm (chiều vắng) nhân viên ngồi chơi quá đông, nhưng giờ cao điểm (trưa/tối cuối tuần) lại thiếu người gây ra món chậm.
- Cần lập kế hoạch tuyển dụng và định biên nhân sự (Part-time vs Full-time) cho cửa hàng mới hoặc mùa cao điểm lễ Tết.

## 2. Căn cứ pháp lý & Chuẩn nghiệp vụ
- Chuẩn mực quản trị tài chính F&B: Prime Cost = COGS + Total Labor Cost (mục tiêu chuẩn ngành 55% - 62% doanh thu tùy mô hình).
- Bộ luật Lao động 2019 (Luật số 45/2019/QH14) về thời giờ làm việc bình thường, làm thêm giờ, làm việc ban đêm và tiền lương làm việc ngày lễ.
- Chỉ số năng suất lao động F&B: Sales per Labor Hour (SPLH) và Labor Cost Percentage.

## 3. Dữ liệu đầu vào cần thu thập
| Thông tin cần có | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Báo cáo doanh thu theo giờ** | Dữ liệu doanh thu và số hóa đơn theo từng khung giờ trong ngày (Hourly Sales Report) của 4 tuần gần nhất. |
| **Tổng quỹ lương & phụ cấp** | Lương cứng Full-time, lương giờ Part-time, phụ cấp ăn ca, thưởng doanh số, BHXH và chi phí tăng ca. |
| **Định mức giá vốn (COGS %)** | Tỷ lệ giá vốn nguyên liệu thực tế của quán trong tháng gần nhất. |
| **Cơ cấu vị trí vận hành** | Số lượng vị trí tối thiểu để mở cửa/đóng cửa (Bếp, Bar, Phục vụ, Thu ngân) và thời gian chuẩn bị đầu/cuối ca. |

## 4. Quy trình thực hiện từng bước
### Bước 1: Tính toán và thiết lập ngưỡng mục tiêu Prime Cost cho mô hình quán
  - Cộng tổng Giá vốn hàng bán (COGS) và Tổng chi phí nhân sự (bao gồm lương, thưởng, ăn ca, BHXH) chia cho Doanh thu thuần để ra Prime Cost % hiện tại.
  - Đặt ngưỡng mục tiêu phù hợp: Cafe/Trà sữa/Fast-food (55-58%), Nhà hàng phục vụ bàn Casual Dining (58-62%), Fine Dining (60-65%).

### Bước 2: Phân tích biểu đồ doanh thu theo giờ (Hourly Sales Curve)
  - Xuất dữ liệu POS theo từng khung 1 giờ (ví dụ 7h-22h) tách riêng Ngày thường (Thứ 2 - Thứ 5) và Cuối tuần (Thứ 6 - Chủ nhật).
  - Xác định rõ các khung giờ mở/đóng cửa, khung giờ thấp điểm (Valley) và các đỉnh cao điểm (Peak Hours).

### Bước 3: Xây dựng cấu trúc ca làm việc gãy/xoay và tỷ lệ Part-time hợp lý
  - Sử dụng nhân sự Full-time làm khung xương cho các vị trí chủ chốt (Bếp trưởng, Quản lý, Thu ngân chính) và phủ giờ cao điểm bằng nhân sự Part-time hoặc ca 4-5 tiếng.
  - Áp dụng ca lệch giờ (Staggered Shifts): không cho toàn bộ nhân viên vào cùng 1 giờ đầu sáng nếu khách chỉ đông từ 11h trưa.

### Bước 4: Theo dõi chỉ số SPLH và điều phối cắt ca linh hoạt (Labor Cut)
  - Tính Doanh thu trên mỗi giờ công (SPLH = Doanh thu / Tổng số giờ làm việc) để làm thước đo xếp lịch ca cho tuần tiếp theo.
  - Trao quyền cho Quản lý ca điều phối cho nhân viên Part-time về sớm (hoặc chuyển sang dọn dẹp sâu) nếu doanh thu thực tế trong ca thấp hơn dự báo.

### Bước 5: Đào tạo chéo (Cross-training) và kiểm soát làm thêm giờ (Overtime)
  - Đào tạo nhân viên có thể kiêm nhiệm (ví dụ: Thu ngân hỗ trợ ra đồ uống đơn giản, Phục vụ hỗ trợ dọn bàn nhanh) để giảm số người chết vị trí giờ vắng.
  - Yêu cầu mọi giờ làm thêm (OT) phải được quản lý duyệt trước bằng văn bản/hệ thống chấm công để tránh đội chi phí lương.

## 5. Công thức & Quy tắc kiểm soát
- Prime Cost = COGS (Giá vốn hàng bán) + Total Labor Cost (Tổng chi phí nhân sự).
- Prime Cost % = (Prime Cost / Doanh thu thuần chưa VAT) x 100% (Mục tiêu an toàn <= 60%; nếu > 65% báo động đỏ).
- Labor Cost % = (Tổng chi phí nhân sự / Doanh thu thuần) x 100% (thường chiếm 18-28% tùy mô hình).
- Sales per Labor Hour (SPLH) = Tổng doanh thu trong ngày (hoặc ca) / Tổng số giờ công thực tế của tất cả nhân viên trong ngày (hoặc ca).

## 6. Lỗi thường gặp & Checklist nghiệm thu
### Lỗi thực tế cần tránh
- [!] Chỉ tính lương cơ bản mà quên cộng tiền ăn ca, thưởng KPI, BHXH và phụ cấp tăng ca ngày lễ vào Labor Cost.
- [!] Xếp lịch nhân viên đồng đều mọi ngày trong tuần (Thứ 2 đông người ngang Thứ 7) gây lãng phí giờ công trầm trọng vào đầu tuần.
- [!] Cắt giảm nhân sự quá mức vào giờ cao điểm khiến thời gian chờ món kéo dài, khách hủy bàn và giảm doanh thu nặng hơn số tiền lương tiết kiệm được.

### Checklist đầu ra bắt buộc
- [ ] Bảng tính theo dõi Prime Cost theo tuần và tháng (tách rõ COGS % và Labor %).
- [ ] Biểu đồ doanh thu theo giờ (Hourly Sales vs Labor Hours) cho ngày thường và cuối tuần.
- [ ] Mẫu bảng xếp ca thông minh (Smart Roster Template) kết hợp ca Full-time và Part-time.
- [ ] Quy định kiểm soát tăng ca (OT Policy) và kế hoạch đào tạo chéo nhân sự.
