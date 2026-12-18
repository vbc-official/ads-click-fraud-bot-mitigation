#!/usr/bin/env python3
"""Python runner and input validator for ads-click-fraud-bot-mitigation."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "146",
  "slug": "ads-click-fraud-bot-mitigation",
  "title": "Phòng chống click ảo và lọc vị trí hiển thị kém chất lượng",
  "description": "Phát hiện dấu hiệu click tặc, bot farm và lưu lượng rác trên Google Ads, Meta Audience Network, TikTok Pangle; thiết lập bộ lọc vị trí hiển thị (Placement Exclusions), chặn IP và cấu hình bảo vệ ngân sách.",
  "category": "Quảng cáo Trả phí Đa kênh (Paid Ads & Growth)",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Dữ liệu chiến dịch bị nghi ngờ",
      "detail": "Báo cáo theo giờ/ngày (Clicks, Invalid Clicks, Impressions, CTR, Bounce Rate, Avg. Engagement Time)."
    },
    {
      "field": "Báo cáo Placement / Where Ads Showed",
      "detail": "Danh sách website, kênh YouTube, ứng dụng mobile đang ngốn ngân sách hiển thị."
    },
    {
      "field": "Nền tảng & Công cụ theo dõi",
      "detail": "Google Ads, Meta Ads, TikTok Ads, GA4, Microsoft Clarity hoặc phần mềm chống click ảo chuyên dụng (ClickCease, CHEQ)."
    },
    {
      "field": "Phạm vi địa lý & Thiết bị",
      "detail": "Khu vực mục tiêu thực tế và tỷ lệ traffic theo thiết bị (Mobile App vs Mobile Web vs Desktop)."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Chẩn đoán dấu hiệu Click ảo / Bot Traffic",
      "actions": [
        "Thêm cột 'Invalid Clicks' và 'Invalid Click Rate' trong Google Ads; kiểm tra các khung giờ đột biến bất thường (ví dụ 2h-4h sáng có hàng trăm click).",
        "Kiểm tra Microsoft Clarity / GA4: nếu tỷ lệ phiên có thời gian tương tác < 2 giây (Dead Clicks / Zero Scroll) chiếm > 70% từ một nhóm thiết bị/vị trí -> xác nhận lưu lượng rác."
      ]
    },
    {
      "stepTitle": "Loại trừ triệt để vị trí hiển thị Mobile App và mạng đối tác rác",
      "actions": [
        "Trên Google Display/PMax: vào Content -> Exclusions -> loại trừ toàn bộ 140+ danh mục Mobile App Categories (đặc biệt là Games, Kids Apps) và tắt Search Partners trong chiến dịch Search.",
        "Trên Meta Ads: tắt 'Audience Network' (hoặc dùng Block List) khi chạy mục tiêu Traffic/Leads; trên TikTok Ads: tắt vị trí 'Pangle' và 'Global App Bundle'."
      ]
    },
    {
      "stepTitle": "Chặn IP nghi vấn và siết chặt cài đặt Địa lý (Location)",
      "actions": [
        "Trong Google Ads Campaign Settings -> IP Exclusions: đưa các dải IP lặp lại nhiều lần không chuyển đổi (trích xuất từ Server Log hoặc công cụ tracking) vào danh sách chặn (tối đa 500 IP/chiến dịch).",
        "Chuyển Location Options sang 'Presence' (người đang ở tại địa bàn) và loại trừ các quốc gia/khu vực thường phát sinh click farm ngoài phạm vi kinh doanh."
      ]
    },
    {
      "stepTitle": "Chuyển đổi mục tiêu tối ưu từ Click sang Conversion / Qualified Lead",
      "actions": [
        "Ngừng dùng chiến lược Maximize Clicks (rất dễ bị bot dẫn dụ); chuyển sang Maximize Conversions hoặc Target CPA kết hợp reCAPTCHA v3 / câu hỏi xác thực trên Form.",
        "Bật Ad Scheduling tắt quảng cáo vào khung giờ khuya (0h-5h sáng) nếu ngành hàng không phát sinh đơn ban đêm."
      ]
    },
    {
      "stepTitle": "Gửi yêu cầu điều tra Invalid Clicks (nếu bị tấn công nặng)",
      "actions": [
        "Thu thập bằng chứng (Timestamp, IP logs, User-Agent, GCLID) nếu bị đối thủ tấn công click tặc quy mô lớn.",
        "Gửi biểu mẫu Click Quality Investigation tới bộ phận hỗ trợ Google Ads để kiểm tra bổ sung và xem xét hoàn tín dụng."
      ]
    }
  ],
  "rules": [
    "Dấu hiệu cảnh báo Bot/Click ảo: CTR > 15%-20% ở Display/Pangle HOẶC Bounce Rate > 90% kèm Avg. Engagement Time < 3 giây.",
    "Giới hạn chặn IP trên Google Ads: tối đa 500 địa chỉ IP (hoặc dải IP dùng dấu `*`) cho mỗi chiến dịch.",
    "Nguyên tắc vàng: Chạy mục tiêu Traffic/Clicks = mời gọi Bot; chạy tối ưu Server-side Conversion + reCAPTCHA = tự động lọc Bot."
  ],
  "pitfalls": [
    "Chạy Google Search với chiến lược Maximize Clicks và để bật Search Partners + Display Network, tạo điều kiện cho mạng rác đốt ngân sách.",
    "Không loại trừ danh mục Mobile App Games trên GDN/YouTube khiến 60%-80% ngân sách rơi vào trẻ em bấm nhầm quảng cáo khi chơi game.",
    "Quá phụ thuộc vào phần mềm chặn IP bên thứ 3 mà quên rằng phần lớn click tặc hiện đại dùng IP 4G/Proxy xoay liên tục."
  ],
  "checklist": [
    "Checklist rà soát và loại trừ vị trí hiển thị rác cho Google Ads (GDN/Search/PMax), Meta Ads và TikTok Ads.",
    "Quy trình phát hiện IP/Traffic bất thường qua Google Ads + GA4 + Clarity.",
    "Bộ cấu hình bảo vệ Form thu Lead (reCAPTCHA, câu hỏi lọc, chuyển đổi mục tiêu Bidding).",
    "Mẫu hồ sơ thu thập bằng chứng gửi Google Ads Click Quality Investigation khi cần."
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
