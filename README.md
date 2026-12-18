# Kiểm soát Prime Cost (COGS + Nhân sự) và xếp ca linh hoạt theo giờ cao điểm

> **Nhóm chuyên môn:** F&B, Nhà hàng, Khách sạn & Du lịch | **Kho độc lập:** `vbc-official/fnb-prime-cost-labor-scheduling` | **Giấy phép:** MIT

Thiết lập hệ thống đo lường và kiểm soát chỉ số Prime Cost (tổng giá vốn hàng bán và chi phí nhân sự), đồng thời xây dựng lịch xếp ca thông minh theo biểu đồ doanh thu từng giờ để tối ưu năng suất lao động mà vẫn đảm bảo chất lượng phục vụ.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Kiểm soát Prime Cost (COGS + Nhân sự) và xếp ca linh hoạt theo giờ cao điểm** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Tổng chi phí nguyên liệu và tiền lương nhân viên đang vượt quá 65% doanh thu, làm teo tóp lợi nhuận dù quán vẫn đông khách.
- Quán gặp tình trạng giờ thấp điểm (chiều vắng) nhân viên ngồi chơi quá đông, nhưng giờ cao điểm (trưa/tối cuối tuần) lại thiếu người gây ra món chậm.
- Cần lập kế hoạch tuyển dụng và định biên nhân sự (Part-time vs Full-time) cho cửa hàng mới hoặc mùa cao điểm lễ Tết.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `fnb-prime-cost-labor-scheduling` để thực hiện: Kiểm soát Prime Cost (COGS + Nhân sự) và xếp ca linh hoạt theo giờ cao điểm."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Kiểm soát Prime Cost (COGS + Nhân sự) và xếp ca linh hoạt theo giờ cao điểm."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Kiểm soát Prime Cost (COGS + Nhân sự) và xếp ca linh hoạt theo giờ cao điểm."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Chuẩn mực quản trị tài chính F&B: Prime Cost = COGS + Total Labor Cost (mục tiêu chuẩn ngành 55% - 62% doanh thu tùy mô hình).
- Bộ luật Lao động 2019 (Luật số 45/2019/QH14) về thời giờ làm việc bình thường, làm thêm giờ, làm việc ban đêm và tiền lương làm việc ngày lễ.
- Chỉ số năng suất lao động F&B: Sales per Labor Hour (SPLH) và Labor Cost Percentage.

## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Báo cáo doanh thu theo giờ** | Dữ liệu doanh thu và số hóa đơn theo từng khung giờ trong ngày (Hourly Sales Report) của 4 tuần gần nhất. |
| **Tổng quỹ lương & phụ cấp** | Lương cứng Full-time, lương giờ Part-time, phụ cấp ăn ca, thưởng doanh số, BHXH và chi phí tăng ca. |
| **Định mức giá vốn (COGS %)** | Tỷ lệ giá vốn nguyên liệu thực tế của quán trong tháng gần nhất. |
| **Cơ cấu vị trí vận hành** | Số lượng vị trí tối thiểu để mở cửa/đóng cửa (Bếp, Bar, Phục vụ, Thu ngân) và thời gian chuẩn bị đầu/cuối ca. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Báo cáo doanh thu theo giờ": "<Dữ liệu doanh thu và số hóa đơn theo từng khung >",
  "Tổng quỹ lương & phụ cấp": "<Lương cứng Full-time, lương giờ Part-time, phụ c>",
  "Định mức giá vốn (COGS %)": "<Tỷ lệ giá vốn nguyên liệu thực tế của quán trong>",
  "Cơ cấu vị trí vận hành": "<Số lượng vị trí tối thiểu để mở cửa/đóng cửa (Bế>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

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

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Prime Cost = COGS (Giá vốn hàng bán) + Total Labor Cost (Tổng chi phí nhân sự).
- Prime Cost % = (Prime Cost / Doanh thu thuần chưa VAT) x 100% (Mục tiêu an toàn <= 60%; nếu > 65% báo động đỏ).
- Labor Cost % = (Tổng chi phí nhân sự / Doanh thu thuần) x 100% (thường chiếm 18-28% tùy mô hình).
- Sales per Labor Hour (SPLH) = Tổng doanh thu trong ngày (hoặc ca) / Tổng số giờ công thực tế của tất cả nhân viên trong ngày (hoặc ca).

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Chỉ tính lương cơ bản mà quên cộng tiền ăn ca, thưởng KPI, BHXH và phụ cấp tăng ca ngày lễ vào Labor Cost.
- [!] Xếp lịch nhân viên đồng đều mọi ngày trong tuần (Thứ 2 đông người ngang Thứ 7) gây lãng phí giờ công trầm trọng vào đầu tuần.
- [!] Cắt giảm nhân sự quá mức vào giờ cao điểm khiến thời gian chờ món kéo dài, khách hủy bàn và giảm doanh thu nặng hơn số tiền lương tiết kiệm được.

### Checklist đầu ra bắt buộc
- [ ] Bảng tính theo dõi Prime Cost theo tuần và tháng (tách rõ COGS % và Labor %).
- [ ] Biểu đồ doanh thu theo giờ (Hourly Sales vs Labor Hours) cho ngày thường và cuối tuần.
- [ ] Mẫu bảng xếp ca thông minh (Smart Roster Template) kết hợp ca Full-time và Part-time.
- [ ] Quy định kiểm soát tăng ca (OT Policy) và kế hoạch đào tạo chéo nhân sự.

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/fnb-prime-cost-labor-scheduling.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\fnb-prime-cost-labor-scheduling` (Windows) hoặc `~/.gemini/config/plugins/fnb-prime-cost-labor-scheduling` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/fnb-prime-cost-labor-scheduling/` vào `.agents/skills/fnb-prime-cost-labor-scheduling` hoặc `.claude/skills/fnb-prime-cost-labor-scheduling`.

### Cấu trúc tệp trong Repository
```text
fnb-prime-cost-labor-scheduling/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/fnb-prime-cost-labor-scheduling/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
