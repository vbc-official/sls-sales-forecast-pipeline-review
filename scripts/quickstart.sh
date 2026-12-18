#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="188"
SKILL_SLUG="sls-sales-forecast-pipeline-review"
REPO_URL="https://github.com/vbc-official/sls-sales-forecast-pipeline-review.git"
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
  printf '  - %s: %s\n' "Chỉ tiêu doanh số kỳ (Quota)" "Mục tiêu doanh thu tháng/quý của từng cá nhân và toàn đội, trừ đi phần đã thực thu/đã ký."
  printf '  - %s: %s\n' "Dữ liệu Pipeline hiện tại trên CRM" "Danh sách toàn bộ Deal đang mở, giá trị, giai đoạn, ngày dự kiến chốt và ngày cập nhật gần nhất."
  printf '  - %s: %s\n' "Tỷ lệ thắng lịch sử (Historical Win Rate)" "Tỷ lệ chuyển đổi thực tế từ từng giai đoạn Pipeline trong 2-4 quý gần nhất."
  printf '  - %s: %s\n' "Chu kỳ bán hàng trung bình" "Số ngày trung bình từ lúc mở Deal đến lúc Closed-Won để đánh giá tính khả thi của ngày chốt dự kiến."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Mẫu bảng Dashboard Dự báo doanh số theo 4 nhóm (Closed, Commit, Best Case, Pipeline)."
  printf '%s\n' "2. [ ] Chương trình họp Pipeline Review 45 phút hàng tuần (Agenda & Deal Inspection Questions)."
  printf '%s\n' "3. [ ] Bộ quy tắc vệ sinh Pipeline (Pipeline Hygiene Checklist) trước mỗi buổi họp."
  printf '%s\n' "4. [ ] Bảng theo dõi Độ chính xác dự báo (Forecast Accuracy) theo từng tháng/quý."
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
