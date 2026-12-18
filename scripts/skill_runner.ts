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
