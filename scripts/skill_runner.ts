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
