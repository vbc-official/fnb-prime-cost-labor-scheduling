#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="306"
SKILL_SLUG="fnb-prime-cost-labor-scheduling"
REPO_URL="https://github.com/vbc-official/fnb-prime-cost-labor-scheduling.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Báo cáo doanh thu theo giờ" "Dữ liệu doanh thu và số hóa đơn theo từng khung giờ trong ngày (Hourly Sales Report) của 4 tuần gần nhất."
  printf '  - %s: %s\n' "Tổng quỹ lương & phụ cấp" "Lương cứng Full-time, lương giờ Part-time, phụ cấp ăn ca, thưởng doanh số, BHXH và chi phí tăng ca."
  printf '  - %s: %s\n' "Định mức giá vốn (COGS %)" "Tỷ lệ giá vốn nguyên liệu thực tế của quán trong tháng gần nhất."
  printf '  - %s: %s\n' "Cơ cấu vị trí vận hành" "Số lượng vị trí tối thiểu để mở cửa/đóng cửa (Bếp, Bar, Phục vụ, Thu ngân) và thời gian chuẩn bị đầu/cuối ca."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Bảng tính theo dõi Prime Cost theo tuần và tháng (tách rõ COGS % và Labor %)."
  printf '%s\n' "2. [ ] Biểu đồ doanh thu theo giờ (Hourly Sales vs Labor Hours) cho ngày thường và cuối tuần."
  printf '%s\n' "3. [ ] Mẫu bảng xếp ca thông minh (Smart Roster Template) kết hợp ca Full-time và Part-time."
  printf '%s\n' "4. [ ] Quy định kiểm soát tăng ca (OT Policy) và kế hoạch đào tạo chéo nhân sự."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
