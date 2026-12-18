#!/usr/bin/env python3
"""Python runner and input validator for sls-sales-forecast-pipeline-review."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "188",
  "slug": "sls-sales-forecast-pipeline-review",
  "title": "Họp rà soát Pipeline và dự báo doanh số bán hàng chính xác",
  "description": "Chuẩn hóa quy trình họp rà soát Pipeline hàng tuần (Pipeline Review) và phương pháp lập dự báo doanh số (Sales Forecasting) theo các hạng mục Commit, Best Case, Pipeline nhằm giúp ban lãnh đạo ra quyết định tài chính và nhân sự chính xác.",
  "category": "Bán hàng B2B/B2C, CRM & Chăm sóc Khách hàng",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Chỉ tiêu doanh số kỳ (Quota)",
      "detail": "Mục tiêu doanh thu tháng/quý của từng cá nhân và toàn đội, trừ đi phần đã thực thu/đã ký."
    },
    {
      "field": "Dữ liệu Pipeline hiện tại trên CRM",
      "detail": "Danh sách toàn bộ Deal đang mở, giá trị, giai đoạn, ngày dự kiến chốt và ngày cập nhật gần nhất."
    },
    {
      "field": "Tỷ lệ thắng lịch sử (Historical Win Rate)",
      "detail": "Tỷ lệ chuyển đổi thực tế từ từng giai đoạn Pipeline trong 2-4 quý gần nhất."
    },
    {
      "field": "Chu kỳ bán hàng trung bình",
      "detail": "Số ngày trung bình từ lúc mở Deal đến lúc Closed-Won để đánh giá tính khả thi của ngày chốt dự kiến."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Làm sạch dữ liệu CRM trước cuộc họp 24 giờ (Pipeline Hygiene)",
      "actions": [
        "Yêu cầu toàn bộ Sales cập nhật trạng thái, ngày chốt dự kiến (Close Date) và bước tiếp theo trước buổi họp; không dùng thời gian họp để nghe đọc lại những gì đã có trên CRM.",
        "Loại bỏ hoặc đẩy lùi các Deal có ngày chốt dự kiến đã quá hạn (Overdue Close Date) hoặc không có tương tác quá 14-21 ngày."
      ]
    },
    {
      "stepTitle": "Phân loại các Deal vào giỏ Dự báo (Forecast Categories)",
      "actions": [
        "Xếp vào nhóm Commit những Deal đã thống nhất giải pháp, đã gặp người duyệt chi và đang ở bước rà soát hợp đồng/lịch thanh toán.",
        "Xếp vào nhóm Best Case những Deal đã gửi báo giá và có tín hiệu tích cực nhưng vẫn còn 1-2 rủi ro chưa giải quyết xong."
      ]
    },
    {
      "stepTitle": "Tính toán Tỷ lệ bao phủ Pipeline (Pipeline Coverage)",
      "actions": [
        "Tính khoảng trống chỉ tiêu (Gap to Quota) = Mục tiêu - (Đã chốt + Commit).",
        "Kiểm tra tỷ lệ bao phủ Pipeline cho phần còn thiếu; nếu tỷ lệ < 3x (với tỷ lệ thắng 25-33%), lập tức kích hoạt chiến dịch tạo Lead/Prospecting bổ sung."
      ]
    },
    {
      "stepTitle": "Điều hành cuộc họp Pipeline Review 45 phút tập trung vào hành động",
      "actions": [
        "Dành 10 phút đầu rà soát tổng quan các chỉ số phễu và tỷ lệ bao phủ.",
        "Dành 35 phút còn lại kiểm tra sâu (Deep Dive) 3-5 Deal lớn nhất hoặc có rủi ro cao nhất (trượt ngày chốt > 2 lần, chưa rõ Economic Buyer) và giao hành động hỗ trợ cụ thể từ quản lý."
      ]
    },
    {
      "stepTitle": "Đối chiếu sai số dự báo (Forecast Accuracy) cuối kỳ",
      "actions": [
        "So sánh con số Commit đầu tháng/giữa tháng với doanh số thực tế đạt được vào cuối kỳ.",
        "Phân tích nguyên nhân các Deal Commit bị trượt để điều chỉnh lại tiêu chí đánh giá ở kỳ sau."
      ]
    }
  ],
  "rules": [
    "Công thức Pipeline Coverage tối thiểu = 1 / Tỷ lệ thắng trung bình (Ví dụ: Tỷ lệ thắng 25% thì cần Pipeline Coverage tối thiểu 4x mục tiêu còn lại).",
    "Quy tắc 2 lần trượt ngày chốt (Two-Push Rule): Bất kỳ Deal nào bị dời Close Date quá 2 lần phải bị hạ bậc khỏi nhóm Commit và bị kiểm tra lại toàn bộ MEDDIC.",
    "Mục tiêu sai số dự báo (Forecast Variance): <= 10% đối với nhóm Commit khi bước vào 2 tuần cuối của tháng/quý."
  ],
  "pitfalls": [
    "Sales giữ nguyên ngày chốt dự kiến là ngày cuối tháng mặc dù mới chỉ gọi điện lần đầu và chu kỳ bán trung bình là 45 ngày.",
    "Quản lý chỉ hỏi 'Tháng này em chốt được bao nhiêu?' rồi tin vào con số cảm tính mà không kiểm tra bằng chứng từng Deal.",
    "Dùng cuộc họp Pipeline Review để chỉ trích cá nhân thay vì cùng tháo gỡ vướng mắc cho thương vụ."
  ],
  "checklist": [
    "Mẫu bảng Dashboard Dự báo doanh số theo 4 nhóm (Closed, Commit, Best Case, Pipeline).",
    "Chương trình họp Pipeline Review 45 phút hàng tuần (Agenda & Deal Inspection Questions).",
    "Bộ quy tắc vệ sinh Pipeline (Pipeline Hygiene Checklist) trước mỗi buổi họp.",
    "Bảng theo dõi Độ chính xác dự báo (Forecast Accuracy) theo từng tháng/quý."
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
