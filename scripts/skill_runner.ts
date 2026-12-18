import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
