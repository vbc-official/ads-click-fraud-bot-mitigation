# Phòng chống click ảo và lọc vị trí hiển thị kém chất lượng

> **Nhóm chuyên môn:** Quảng cáo Trả phí Đa kênh (Paid Ads & Growth) | **Kho độc lập:** `vbc-official/ads-click-fraud-bot-mitigation` | **Giấy phép:** MIT

Phát hiện dấu hiệu click tặc, bot farm và lưu lượng rác trên Google Ads, Meta Audience Network, TikTok Pangle; thiết lập bộ lọc vị trí hiển thị (Placement Exclusions), chặn IP và cấu hình bảo vệ ngân sách.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Phòng chống click ảo và lọc vị trí hiển thị kém chất lượng** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Chiến dịch Google Search/Display hoặc Meta/TikTok có lượng click tăng đột biến bất thường trong vài giờ, CTR cao vọt nhưng Time on Site = 0-2 giây và không có chuyển đổi.
- Chạy Google Display Network (GDN) hoặc YouTube/Meta/TikTok nhưng toàn hiển thị trên các ứng dụng mobile game miễn phí, trang tin rác.
- Ngành có mức độ cạnh tranh cao (Bất động sản, Thẩm mỹ, Sửa chữa điện lạnh, Cứu hộ, Nha khoa) thường xuyên bị đối thủ dùng tool hoặc người click phá.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `ads-click-fraud-bot-mitigation` để thực hiện: Phòng chống click ảo và lọc vị trí hiển thị kém chất lượng."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Phòng chống click ảo và lọc vị trí hiển thị kém chất lượng."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Phòng chống click ảo và lọc vị trí hiển thị kém chất lượng."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Cơ chế lọc Invalid Clicks tự động của Google Ads (Invalid Clicks & Invalid Interactions columns) và quy trình yêu cầu kiểm tra hoàn tiền Click Quality.
- Cấu trúc kiểm soát Placement trên Google (Content Suitability, App Category Exclusion), Meta (Placement Controls / Block Lists) và TikTok (Pangle Exclusion).
- Công cụ phân tích nhật ký truy cập (Server Logs, GA4 Engagement Time, Microsoft Clarity) để xác định IP/User-Agent bất thường.

## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Dữ liệu chiến dịch bị nghi ngờ** | Báo cáo theo giờ/ngày (Clicks, Invalid Clicks, Impressions, CTR, Bounce Rate, Avg. Engagement Time). |
| **Báo cáo Placement / Where Ads Showed** | Danh sách website, kênh YouTube, ứng dụng mobile đang ngốn ngân sách hiển thị. |
| **Nền tảng & Công cụ theo dõi** | Google Ads, Meta Ads, TikTok Ads, GA4, Microsoft Clarity hoặc phần mềm chống click ảo chuyên dụng (ClickCease, CHEQ). |
| **Phạm vi địa lý & Thiết bị** | Khu vực mục tiêu thực tế và tỷ lệ traffic theo thiết bị (Mobile App vs Mobile Web vs Desktop). |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Dữ liệu chiến dịch bị nghi ngờ": "<Báo cáo theo giờ/ngày (Clicks, Invalid Clicks, I>",
  "Báo cáo Placement / Where Ads Showed": "<Danh sách website, kênh YouTube, ứng dụng mobile>",
  "Nền tảng & Công cụ theo dõi": "<Google Ads, Meta Ads, TikTok Ads, GA4, Microsoft>",
  "Phạm vi địa lý & Thiết bị": "<Khu vực mục tiêu thực tế và tỷ lệ traffic theo t>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Chẩn đoán dấu hiệu Click ảo / Bot Traffic
  - Thêm cột 'Invalid Clicks' và 'Invalid Click Rate' trong Google Ads; kiểm tra các khung giờ đột biến bất thường (ví dụ 2h-4h sáng có hàng trăm click).
  - Kiểm tra Microsoft Clarity / GA4: nếu tỷ lệ phiên có thời gian tương tác < 2 giây (Dead Clicks / Zero Scroll) chiếm > 70% từ một nhóm thiết bị/vị trí -> xác nhận lưu lượng rác.

### Bước 2: Loại trừ triệt để vị trí hiển thị Mobile App và mạng đối tác rác
  - Trên Google Display/PMax: vào Content -> Exclusions -> loại trừ toàn bộ 140+ danh mục Mobile App Categories (đặc biệt là Games, Kids Apps) và tắt Search Partners trong chiến dịch Search.
  - Trên Meta Ads: tắt 'Audience Network' (hoặc dùng Block List) khi chạy mục tiêu Traffic/Leads; trên TikTok Ads: tắt vị trí 'Pangle' và 'Global App Bundle'.

### Bước 3: Chặn IP nghi vấn và siết chặt cài đặt Địa lý (Location)
  - Trong Google Ads Campaign Settings -> IP Exclusions: đưa các dải IP lặp lại nhiều lần không chuyển đổi (trích xuất từ Server Log hoặc công cụ tracking) vào danh sách chặn (tối đa 500 IP/chiến dịch).
  - Chuyển Location Options sang 'Presence' (người đang ở tại địa bàn) và loại trừ các quốc gia/khu vực thường phát sinh click farm ngoài phạm vi kinh doanh.

### Bước 4: Chuyển đổi mục tiêu tối ưu từ Click sang Conversion / Qualified Lead
  - Ngừng dùng chiến lược Maximize Clicks (rất dễ bị bot dẫn dụ); chuyển sang Maximize Conversions hoặc Target CPA kết hợp reCAPTCHA v3 / câu hỏi xác thực trên Form.
  - Bật Ad Scheduling tắt quảng cáo vào khung giờ khuya (0h-5h sáng) nếu ngành hàng không phát sinh đơn ban đêm.

### Bước 5: Gửi yêu cầu điều tra Invalid Clicks (nếu bị tấn công nặng)
  - Thu thập bằng chứng (Timestamp, IP logs, User-Agent, GCLID) nếu bị đối thủ tấn công click tặc quy mô lớn.
  - Gửi biểu mẫu Click Quality Investigation tới bộ phận hỗ trợ Google Ads để kiểm tra bổ sung và xem xét hoàn tín dụng.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Dấu hiệu cảnh báo Bot/Click ảo: CTR > 15%-20% ở Display/Pangle HOẶC Bounce Rate > 90% kèm Avg. Engagement Time < 3 giây.
- Giới hạn chặn IP trên Google Ads: tối đa 500 địa chỉ IP (hoặc dải IP dùng dấu `*`) cho mỗi chiến dịch.
- Nguyên tắc vàng: Chạy mục tiêu Traffic/Clicks = mời gọi Bot; chạy tối ưu Server-side Conversion + reCAPTCHA = tự động lọc Bot.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Chạy Google Search với chiến lược Maximize Clicks và để bật Search Partners + Display Network, tạo điều kiện cho mạng rác đốt ngân sách.
- [!] Không loại trừ danh mục Mobile App Games trên GDN/YouTube khiến 60%-80% ngân sách rơi vào trẻ em bấm nhầm quảng cáo khi chơi game.
- [!] Quá phụ thuộc vào phần mềm chặn IP bên thứ 3 mà quên rằng phần lớn click tặc hiện đại dùng IP 4G/Proxy xoay liên tục.

### Checklist đầu ra bắt buộc
- [ ] Checklist rà soát và loại trừ vị trí hiển thị rác cho Google Ads (GDN/Search/PMax), Meta Ads và TikTok Ads.
- [ ] Quy trình phát hiện IP/Traffic bất thường qua Google Ads + GA4 + Clarity.
- [ ] Bộ cấu hình bảo vệ Form thu Lead (reCAPTCHA, câu hỏi lọc, chuyển đổi mục tiêu Bidding).
- [ ] Mẫu hồ sơ thu thập bằng chứng gửi Google Ads Click Quality Investigation khi cần.

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/ads-click-fraud-bot-mitigation.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\ads-click-fraud-bot-mitigation` (Windows) hoặc `~/.gemini/config/plugins/ads-click-fraud-bot-mitigation` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/ads-click-fraud-bot-mitigation/` vào `.agents/skills/ads-click-fraud-bot-mitigation` hoặc `.claude/skills/ads-click-fraud-bot-mitigation`.

### Cấu trúc tệp trong Repository
```text
ads-click-fraud-bot-mitigation/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/ads-click-fraud-bot-mitigation/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
