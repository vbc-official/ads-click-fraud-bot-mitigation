#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="146"
SKILL_SLUG="ads-click-fraud-bot-mitigation"
REPO_URL="https://github.com/vbc-official/ads-click-fraud-bot-mitigation.git"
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
  printf '  - %s: %s\n' "Dữ liệu chiến dịch bị nghi ngờ" "Báo cáo theo giờ/ngày (Clicks, Invalid Clicks, Impressions, CTR, Bounce Rate, Avg. Engagement Time)."
  printf '  - %s: %s\n' "Báo cáo Placement / Where Ads Showed" "Danh sách website, kênh YouTube, ứng dụng mobile đang ngốn ngân sách hiển thị."
  printf '  - %s: %s\n' "Nền tảng & Công cụ theo dõi" "Google Ads, Meta Ads, TikTok Ads, GA4, Microsoft Clarity hoặc phần mềm chống click ảo chuyên dụng (ClickCease, CHEQ)."
  printf '  - %s: %s\n' "Phạm vi địa lý & Thiết bị" "Khu vực mục tiêu thực tế và tỷ lệ traffic theo thiết bị (Mobile App vs Mobile Web vs Desktop)."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Checklist rà soát và loại trừ vị trí hiển thị rác cho Google Ads (GDN/Search/PMax), Meta Ads và TikTok Ads."
  printf '%s\n' "2. [ ] Quy trình phát hiện IP/Traffic bất thường qua Google Ads + GA4 + Clarity."
  printf '%s\n' "3. [ ] Bộ cấu hình bảo vệ Form thu Lead (reCAPTCHA, câu hỏi lọc, chuyển đổi mục tiêu Bidding)."
  printf '%s\n' "4. [ ] Mẫu hồ sơ thu thập bằng chứng gửi Google Ads Click Quality Investigation khi cần."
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
