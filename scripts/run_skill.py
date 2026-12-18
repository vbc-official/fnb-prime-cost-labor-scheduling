#!/usr/bin/env python3
"""Python runner and input validator for fnb-prime-cost-labor-scheduling."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "306",
  "slug": "fnb-prime-cost-labor-scheduling",
  "title": "Kiểm soát Prime Cost (COGS + Nhân sự) và xếp ca linh hoạt theo giờ cao điểm",
  "description": "Thiết lập hệ thống đo lường và kiểm soát chỉ số Prime Cost (tổng giá vốn hàng bán và chi phí nhân sự), đồng thời xây dựng lịch xếp ca thông minh theo biểu đồ doanh thu từng giờ để tối ưu năng suất lao động mà vẫn đảm bảo chất lượng phục vụ.",
  "category": "F&B, Nhà hàng, Khách sạn & Du lịch",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Báo cáo doanh thu theo giờ",
      "detail": "Dữ liệu doanh thu và số hóa đơn theo từng khung giờ trong ngày (Hourly Sales Report) của 4 tuần gần nhất."
    },
    {
      "field": "Tổng quỹ lương & phụ cấp",
      "detail": "Lương cứng Full-time, lương giờ Part-time, phụ cấp ăn ca, thưởng doanh số, BHXH và chi phí tăng ca."
    },
    {
      "field": "Định mức giá vốn (COGS %)",
      "detail": "Tỷ lệ giá vốn nguyên liệu thực tế của quán trong tháng gần nhất."
    },
    {
      "field": "Cơ cấu vị trí vận hành",
      "detail": "Số lượng vị trí tối thiểu để mở cửa/đóng cửa (Bếp, Bar, Phục vụ, Thu ngân) và thời gian chuẩn bị đầu/cuối ca."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Tính toán và thiết lập ngưỡng mục tiêu Prime Cost cho mô hình quán",
      "actions": [
        "Cộng tổng Giá vốn hàng bán (COGS) và Tổng chi phí nhân sự (bao gồm lương, thưởng, ăn ca, BHXH) chia cho Doanh thu thuần để ra Prime Cost % hiện tại.",
        "Đặt ngưỡng mục tiêu phù hợp: Cafe/Trà sữa/Fast-food (55-58%), Nhà hàng phục vụ bàn Casual Dining (58-62%), Fine Dining (60-65%)."
      ]
    },
    {
      "stepTitle": "Phân tích biểu đồ doanh thu theo giờ (Hourly Sales Curve)",
      "actions": [
        "Xuất dữ liệu POS theo từng khung 1 giờ (ví dụ 7h-22h) tách riêng Ngày thường (Thứ 2 - Thứ 5) và Cuối tuần (Thứ 6 - Chủ nhật).",
        "Xác định rõ các khung giờ mở/đóng cửa, khung giờ thấp điểm (Valley) và các đỉnh cao điểm (Peak Hours)."
      ]
    },
    {
      "stepTitle": "Xây dựng cấu trúc ca làm việc gãy/xoay và tỷ lệ Part-time hợp lý",
      "actions": [
        "Sử dụng nhân sự Full-time làm khung xương cho các vị trí chủ chốt (Bếp trưởng, Quản lý, Thu ngân chính) và phủ giờ cao điểm bằng nhân sự Part-time hoặc ca 4-5 tiếng.",
        "Áp dụng ca lệch giờ (Staggered Shifts): không cho toàn bộ nhân viên vào cùng 1 giờ đầu sáng nếu khách chỉ đông từ 11h trưa."
      ]
    },
    {
      "stepTitle": "Theo dõi chỉ số SPLH và điều phối cắt ca linh hoạt (Labor Cut)",
      "actions": [
        "Tính Doanh thu trên mỗi giờ công (SPLH = Doanh thu / Tổng số giờ làm việc) để làm thước đo xếp lịch ca cho tuần tiếp theo.",
        "Trao quyền cho Quản lý ca điều phối cho nhân viên Part-time về sớm (hoặc chuyển sang dọn dẹp sâu) nếu doanh thu thực tế trong ca thấp hơn dự báo."
      ]
    },
    {
      "stepTitle": "Đào tạo chéo (Cross-training) và kiểm soát làm thêm giờ (Overtime)",
      "actions": [
        "Đào tạo nhân viên có thể kiêm nhiệm (ví dụ: Thu ngân hỗ trợ ra đồ uống đơn giản, Phục vụ hỗ trợ dọn bàn nhanh) để giảm số người chết vị trí giờ vắng.",
        "Yêu cầu mọi giờ làm thêm (OT) phải được quản lý duyệt trước bằng văn bản/hệ thống chấm công để tránh đội chi phí lương."
      ]
    }
  ],
  "rules": [
    "Prime Cost = COGS (Giá vốn hàng bán) + Total Labor Cost (Tổng chi phí nhân sự).",
    "Prime Cost % = (Prime Cost / Doanh thu thuần chưa VAT) x 100% (Mục tiêu an toàn <= 60%; nếu > 65% báo động đỏ).",
    "Labor Cost % = (Tổng chi phí nhân sự / Doanh thu thuần) x 100% (thường chiếm 18-28% tùy mô hình).",
    "Sales per Labor Hour (SPLH) = Tổng doanh thu trong ngày (hoặc ca) / Tổng số giờ công thực tế của tất cả nhân viên trong ngày (hoặc ca)."
  ],
  "pitfalls": [
    "Chỉ tính lương cơ bản mà quên cộng tiền ăn ca, thưởng KPI, BHXH và phụ cấp tăng ca ngày lễ vào Labor Cost.",
    "Xếp lịch nhân viên đồng đều mọi ngày trong tuần (Thứ 2 đông người ngang Thứ 7) gây lãng phí giờ công trầm trọng vào đầu tuần.",
    "Cắt giảm nhân sự quá mức vào giờ cao điểm khiến thời gian chờ món kéo dài, khách hủy bàn và giảm doanh thu nặng hơn số tiền lương tiết kiệm được."
  ],
  "checklist": [
    "Bảng tính theo dõi Prime Cost theo tuần và tháng (tách rõ COGS % và Labor %).",
    "Biểu đồ doanh thu theo giờ (Hourly Sales vs Labor Hours) cho ngày thường và cuối tuần.",
    "Mẫu bảng xếp ca thông minh (Smart Roster Template) kết hợp ca Full-time và Part-time.",
    "Quy định kiểm soát tăng ca (OT Policy) và kế hoạch đào tạo chéo nhân sự."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
