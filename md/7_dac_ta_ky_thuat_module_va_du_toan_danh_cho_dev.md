# ĐẶC TẢ KỸ THUẬT PHÂN RÃ MODULE, LỘ TRÌNH SPRINT & DỰ TOÁN MAN-DAYS (BẢN LÀM VIỆC VỚI ĐỘI CODE / VICO GROUP) — DỰ ÁN LUẬT PANDORA

- **Đối tượng sử dụng tài liệu:** Kỹ sư cầu nối (BrSE), Quản lý dự án & Đội ngũ Kỹ thuật / Lập trình (`VICO Group` hoặc Team Dev triển khai).
- **Tài liệu song hành (ánh xạ 1-1 mã hạng mục):** Đối ứng trực tiếp với bản trình Giám đốc tại `6_bao_cao_de_xuat_module_va_du_toan_luat_pandora.md`.
- **Ngày lập:** `15/12/2026`
- **Mục đích:** Chuẩn hóa yêu cầu kỹ thuật (`Website CMS + SEO/GEO Core` và `Web App PWA`), khóa trần phạm vi (`In-scope / Out-of-scope`), tiêu chí nghiệm thu kỹ thuật (`Technical SLA`) và định mức `Man-days` cho từng Module từ `1.1` đến `3.3`.

---

## PHẦN I. ĐỊNH HƯỚNG KIẾN TRÚC KỸ THUẬT & NGUYÊN TẮC TÁCH LỚP

### 1.1. Mục tiêu kiến trúc cốt lõi
Toàn bộ kiến trúc kỹ thuật của `https://pandoralegal.com/` phục vụ trực tiếp phễu chuyển đổi: **Search & AI Citation Discovery (`SEO + GEO`) ➔ On-site Trust & Pre-Qualification (`Adaptive UI/UX`) ➔ Real-time Lead Capture & Fast Callback (`Web App PWA`)**.

### 1.2. Kiến trúc 2 lớp (`Content Website Layer` + `Interactive Web App Layer`)
1. **Lớp 1 — `Website & Structured Content Repository` *(Nhóm 1: Cơ bản bắt buộc — `Module 1.1 -> 1.3`)*:**
   - Tập trung vào SSR/Static-cached rendering tốc độ cao (`LCP < 1.5s`), cấu trúc nội dung có `Information Gain` cao phục vụ cả Googlebot truyền thống lẫn AI Crawlers (`GPTBot`, `Google-Extended`, `PerplexityBot`), tự động sinh đồ thị thực thể `JSON-LD Schema`, `/llms.txt`, `sitemap.xml` động và bảo toàn 100% SEO equity qua bảng `HTTP 301 Redirect`.
2. **Lớp 2 — `Interactive Web App & Lawyer PWA Workspace` *(Nhóm 2: Cần thiết `Module 2.1 -> 2.3` & Nhóm 3: Mở rộng `Module 3.1 -> 3.3`)*:**
   - Các module ứng dụng tương tác 2 chiều dạng SPA/Drawer phía Client kết hợp bàn làm việc nội bộ chuẩn **Progressive Web App (`PWA` — `manifest.json` + `Service Worker`)** cài đặt trực tiếp lên iOS/Android & Desktop.
   - Đẩy cảnh báo thời gian thực chi phí `0đ/tháng` thông qua **`Web Push API (VAPID)` + `Telegram Bot Webhook` + `SMTP/Transactional Email`**, giúp Luật sư phản hồi Lead trong `5 – 15 phút` mà không cần xây dựng Native Mobile App trên App Store/Google Play.

### 1.3. Yêu cầu nâng cấp nền tảng đối với nhà thầu (VICO Group)
- Bắt buộc triển khai trên **Core nền tảng thế hệ mới** (ví dụ `.NET 8+ / ASP.NET Core` hoặc stack hiện đại tương đương), thay thế hoàn toàn bản legacy `ASP.NET MVC 5.3 (.NET Framework 4.0)` đang bị lỗi `HTTP 500` ở bộ encoder `format=webp`, lỗi `Cache-Control TTL = 0s` (gây tải lại `7.2 MB` PNG mỗi lần mở trang) và lỗi thiếu thẻ semantic `H1–H6`.
- Thiết kế kiến trúc mở (`Extension Hooks / Webhook / REST API JSON`) để lắp ghép cuốn chiếu từng Module theo **Agile Sprint** mà không phải refactor lõi.

---

## PHẦN II. ĐẶC TẢ KỸ THUẬT CHI TIẾT 9 MODULE (3 NHÓM) & TRẦN GIỚI HẠN PHẠM VI (`SCOPE CAP`)

### 1. NHÓM 1 — CÁC MODULE CƠ BẢN BẮT BUỘC *(Lớp Website & Kho Dữ liệu Chuẩn SEO / GEO)*

| Mã Module | Đặc tả Chức năng & Yêu cầu Kỹ thuật (`In-Scope`) | Mục tiêu Nghiệp vụ & Kỹ thuật | Trần Giới hạn Phạm vi (`Out-of-Scope`) & Tiêu chí Nghiệm thu (`SLA`) |
|---|---|---|---|
| **Module 1.1** | **Frontend UI/UX, Service Landing Pages & Lawyer Profiles (`Adaptive UX`)**<br>• Tái cấu trúc IA & Navigation (7 mục + CTA Header), Homepage 9 sections theo hành trình chuyển đổi, trang Giới thiệu, Liên hệ.<br>• Template **5 – 6 Service Landing Pages** chuẩn 8 khối semantic HTML (`H1` duy nhất, `H2/H3` phân cấp): *Phạm vi xử lý, Khi nào cần LS, Quy trình, Minh bạch nguyên tắc phí, Checklist hồ sơ, FAQ Accordion, Luật sư phụ trách, Contextual CTA*.<br>• Chuẩn hóa **Directory & Profile 7 Luật sư** (`/doi-ngu-luat-su/[slug]`, đưa Giám đốc LS. Bùi Xuân Lai lên đầu, xóa cấu trúc slug/title cũ `*-vs-bui-xuan-lai`) + khối *Case Snapshots ẩn danh*.<br>• Top Notification Bar thông báo nghỉ lễ có trường `expired_at` tự động ẩn.<br>• **Adaptive UX:** Mobile dùng duy nhất 1 thanh đáy `Sticky Bottom Action Bar` (chống đè floating widgets); Desktop hiển thị `QR Zalo Modal/Popover` thay cho link `tel:` thuần, có `Sticky TOC` và nút **Tải `PDF` Hồ sơ năng lực pháp lý (`Company Profile`)** cho khách hàng Doanh nghiệp. | • Xóa bỏ 100% dead-click trên banner dịch vụ PNG cũ.<br>• Giảm Bounce Rate trong 5 giây đầu và chuẩn hóa tín hiệu `E-E-A-T` ở cấp giao diện. | • **Out-of-scope:** Không thiết kế hiệu ứng WebGL/3D animation phức tạp, không đa ngôn ngữ ở GĐ1.<br>• **SLA:** `0` lỗi broken social links; tương thích hoàn chỉnh Mobile (`360px+`) & Desktop (`1280px+`); đúng chuẩn semantic `H1–H3` trên toàn bộ landing pages. |
| **Module 1.2** | **Structured Content CMS & Media Optimization Pipeline**<br>• Form quản trị bài viết chia trường dữ liệu có cấu trúc (`Structured Fields`) phục vụ GEO: `direct_answer_summary` (hộp tóm tắt 30s), `judicial_perspective` (nhận định thực tiễn xét xử), `body_html` (Rich Text chuẩn `H2/H3`), `faq_items[]`, `author_lawyer_id` (`reviewedBy`).<br>• **On-page Video Player + Transcript Block:** Nhúng trình phát video ngay trên trang bài viết/kiến thức kèm mục lục timestamp & văn bản tóm tắt (không link trực tiếp đẩy user rời domain sang `youtube.com`).<br>• **Image Pipeline:** Upload ảnh tự động convert/serve định dạng `WebP/AVIF`, gắn `loading="lazy"`, `width/height` chống CLS và trả HTTP Header `Cache-Control: public, max-age=31536000, immutable` cho static/resized assets.<br>• **Input Validation:** Tự động sinh `slug` chuẩn `kebab-case` không dấu, validate chặn lỗi paste raw URL (`https://...`) vào `<title>` hoặc `slug`. | • Cung cấp nội dung có `Information Gain` cao và cấu trúc rõ ràng để LLM/AI Search dễ trích xuất & gắn citation link.<br>• Xử lý triệt để lỗi `HTTP 500` WebP và payload `7.3 MB` PNG hiện hữu. | • **Out-of-scope:** Chỉ cần 1 – 2 role Admin cơ bản (`Admin / Content Editor`), chưa làm workflow duyệt bài đa cấp hay AI tự viết bài trong CMS.<br>• **SLA:** Tổng dung lượng tải trang chủ lần đầu `< 1.2 MB`, lần tải lại từ cache `< 100 KB`; `0` lỗi `HTTP 500` trong Network/Console. |
| **Module 1.3** | **Automated Technical SEO/GEO Engine & `301` Migration Map**<br>• **Connected JSON-LD Entity Graph** tự động render từ DB vào `<head>`: `LegalService` + `LocalBusiness` (có `disambiguatingDescription` phân biệt pháp nhân *Công ty Luật TNHH Pandora* với *Pandora Papers*), `Attorney`/`Person` (kèm mảng `sameAs` trỏ các bài báo uy tín `lsvn.vn`...), `FAQPage`, `Article` (`author` / `reviewedBy`), `BreadcrumbList`.<br>• Tự động xuất endpoint tĩnh/động **`/llms.txt`** (chuẩn Markdown tóm tắt thực thể, dịch vụ, luật sư, URL chính cho AI Agents) và **`/sitemap.xml` động** cập nhật tức thì khi CRUD bài viết/dịch vụ/luật sư; chuẩn hóa `robots.txt` (chặn `/tim-kiem*` internal search) & self-referencing `canonical` chuẩn cho phân trang.<br>• **Zero-Loss `301` Redirect Engine:** Cấu hình bảng chuyển hướng `HTTP 301` chính xác cho toàn bộ **21 URL bài viết cấp root (`/{old-slug}/`)** (kể cả 4 URL lỗi `https-lsvn-vn-...`) và **7 URL nhân sự cũ**; trả `HTTP 404/410` chuẩn cho URL rác thay vì lỗi Soft-404 (`302` về `/`). | • Xóa hoàn toàn hiện tượng Google AI Overview nhầm thực thể *Pandora Papers*.<br>• Bảo toàn 100% thứ hạng tìm kiếm cũ và dọn sạch các Sitelinks xấu trên Google SERP. | • **Out-of-scope:** Không bao gồm dịch vụ đi backlink off-page hay viết bài SEO thuê hàng tháng.<br>• **SLA:** Pass `100%` trên Google Rich Results Test / Schema Validator; test tự động toàn bộ 28 URL cũ trả đúng mã `301 Moved Permanently` tới đích mới. |

---

### 2. NHÓM 2 — CÁC MODULE CẦN THIẾT *(Lớp `Web App` Tương tác Tiếp nhận & Bàn làm việc Di động `PWA` cho Luật sư)*

| Mã Module | Đặc tả Chức năng & Yêu cầu Kỹ thuật (`In-Scope`) | Mục tiêu Nghiệp vụ & Kỹ thuật | Trần Giới hạn Phạm vi (`Out-of-Scope`) & Tiêu chí Nghiệm thu (`SLA`) |
|---|---|---|---|
| **Module 2.1** | **Client-Side Interactive Legal Intake & Booking Web App**<br>• Giao diện dạng **Multi-step Drawer / SPA Stepper** mở tức thì không reload trang, tối ưu chạm 1 ngón tay trên Mobile:<br>  - *Step 1:* Chọn `practice_area` (5 lĩnh vực).<br>  - *Step 2:* Chọn `case_stage` / cờ `is_urgent` (ưu tiên Hình sự / Giấy triệu tập) + Upload đính kèm ảnh chụp/PDF tài liệu từ camera/máy (`multipart/form-data`, giới hạn loại file & dung lượng, quét định dạng an toàn).<br>  - *Step 3:* Chọn kênh liên hệ (`Phone / Zalo / Office Meeting`), khung giờ mong muốn, nhập `phone` (validate SĐT VN, **không bắt buộc `email`**) + checkbox đồng ý bảo mật thông tin.<br>• Chống spam nhẹ không gây ma sát (`Cloudflare Turnstile` / Honeypot + IP Rate-limiting).<br>• Kết thúc trả về `ticket_code` (VD: `PDR-2612-001`) + render động **Checklist hồ sơ cần chuẩn bị** theo đúng `practice_area` đã chọn. | • Giảm tối đa drop-off rate so với form truyền thống ép nhập Email.<br>• Thu thập đủ dữ liệu sơ bộ (`pre-qualification`) để Luật sư sẵn sàng tư vấn sâu ngay ở cuộc gọi đầu. | • **Out-of-scope:** Không tích hợp cổng thanh toán online (VNPay/MoMo), không đồng bộ lịch 2 chiều Google Calendar cá nhân phức tạp.<br>• **SLA:** Thao tác hoàn tất `< 30 giây`; chặn spam bot hiệu quả; lưu kèm `source_url` & `utm_*` của trang khách đứng trước khi mở Web App. |
| **Module 2.2** | **Lawyer Workspace Web App (`PWA`) & Zero-Cost Real-Time Alerting**<br>• Ứng dụng Web App nội bộ cấu hình chuẩn **PWA** (`Web App Manifest`, `Service Worker`, Add-to-Home-Screen trên iOS Safari & Android Chrome).<br>• **Real-time Notification (`0đ/tháng`):** Ngay khi phát sinh Ticket mới ở Module 2.1, Backend bắn bất đồng bộ qua **`Web Push Notification (VAPID)` + `Telegram Bot API` + `Email`** (format tin nhắn cảnh báo đỏ riêng khi `is_urgent = true`).<br>• **Mobile-first Ticket View:** Xem chi tiết Ticket, preview ảnh/PDF đính kèm, thấy rõ bài viết/trang dịch vụ nguồn khách vừa đọc, nút `tel:` & deep-link `https://zalo.me/{phone}` 1 chạm.<br>• **4-Stage Mini Pipeline:** `NEW` (Mới) ➔ `IN_PROGRESS` (Đã phân công / Đang tư vấn) ➔ `WON` (Đã ký HĐ) / `LOST` (Từ chối) + `internal_note` & gắn `assigned_lawyer_id`. Xuất danh sách ra `Excel/CSV`. | • Đảm bảo SLA phản hồi khách hàng trong **5 – 15 phút** kể cả khi Luật sư đang di chuyển ngoài văn phòng.<br>• Quản lý tập trung 100% lead từ Web, không thất thoát và không tốn phí thuê bao CRM hàng tháng. | • **Out-of-scope:** Tối đa `10` tài khoản nội bộ, đúng `4` trạng thái cố định; không build Native App đưa lên App Store/Play Store; không làm chat live 2 chiều hoặc quản lý công nợ/kế toán.<br>• **SLA:** Độ trễ bắn thông báo Telegram/Web Push `< 5 giây` kể từ lúc khách submit. |
| **Module 2.3** | **Conversion Attribution Dashboard & `GA4` Event Tracking**<br>• Tracking client-side & server-side cho 3 nhóm sự kiện chuyển đổi: `click_call`, `click_zalo`, `submit_intake_ticket`, luôn gắn kèm metadata `{ page_path, content_type, practice_area, device_type }`.<br>• Đẩy DataLayer / Custom Events chuẩn sang **`Google Analytics 4 (GA4)`** và kết nối `Google Search Console`.<br>• Màn hình **Attribution Summary** gọn ngay trong Web App Quản trị (Module 2.2): Top bài viết/trang dịch vụ tạo ra nhiều liên hệ nhất, biểu đồ lượng ticket theo lĩnh vực và tỷ lệ chuyển đổi sang trạng thái `WON` (Đã ký HĐ). | • Khép kín vòng lặp dữ liệu giữa **Nhóm 1 (SEO/GEO Content)** và **Doanh thu thực tế** để biết chính xác nhóm nội dung nào đẻ ra khách chốt hợp đồng. | • **Out-of-scope:** Không xây hệ thống BI tùy biến báo cáo động hay đồng bộ chi phí tự động từ tài khoản Google Ads/Facebook Ads API.<br>• **SLA:** Ghi nhận chính xác nguồn trang gốc (`landing_page` & `referrer_page`) của 100% phiếu đặt lịch và sự kiện click liên hệ. |

---

### 3. NHÓM 3 — CÁC MODULE MỞ RỘNG *(Các `Web App` Chuyên sâu Độc lập — Triển khai ở Sprint 3+ theo nhu cầu)*

| Mã Module | Đặc tả Chức năng & Yêu cầu Kỹ thuật (`In-Scope`) | Mục tiêu Nghiệp vụ & Kỹ thuật | Trần Giới hạn Phạm vi (`Out-of-Scope`) |
|---|---|---|---|
| **Module 3.1** | **Self-Service Legal Calculators & 60s Case Readiness Diagnostic Web App**<br>• Các micro-apps chạy rule-based deterministic logic ngay trên Frontend/API:<br>  1. *Tính tạm ứng án phí dân sự/đất đai/kinh doanh thương mại* (công thức bậc thang theo Nghị quyết `326/2016/UBTVQH14`, xét miễn giảm người cao tuổi $\ge 60$).<br>  2. *Mô phỏng chia thừa kế theo pháp luật & cảnh báo người thừa kế không phụ thuộc di chúc* (`Điều 644, 651 BLDS 2015`).<br>  3. *Ước tính thuế TNCN & lệ phí trước bạ sang tên Sổ đỏ* + *Decision-tree 5 câu hỏi kiểm tra điều kiện khởi kiện (60s)*.<br>• Nút CTA đẩy toàn bộ JSON thông số khách vừa tính vào thẳng `Module 2.1` (khách không phải nhập lại) + nút Share Web Share API / Zalo link. | • Tạo công cụ interactive kéo organic traffic, backlink & viral share qua Zalo gia đình; pre-qualify khách hàng có tài sản tranh chấp rõ ràng. | • Thuần túy tính toán theo công thức quy tắc cố định do Luật sư duyệt (0 tốn chi phí LLM token), luôn kèm disclaimer tham khảo sơ bộ. |
| **Module 3.2** | **Citation-Locked RAG AI Legal Intake Assistant (24/7 Web App)**<br>• Widget Chat AI thời gian thực hoạt động 24/7 trên Website, áp dụng kiến trúc **Closed-Domain RAG** (Vector Embedding / Hybrid Search chỉ truy xuất trên tập dữ liệu Bài viết, Trang dịch vụ & FAQ đã xuất bản ở Nhóm 1).<br>• **Guardrails nghiêm ngặt:** System Prompt khóa nguồn (trả lời kèm trích dẫn link bài viết trên web; từ chối phán xét kết quả thắng/thua; chặn bộ từ khóa vi phạm Luật Luật sư).<br>• Tự động trích xuất thông tin (`Function Calling / Structured Output`: Tên, SĐT, Lĩnh vực, Tóm tắt vụ việc 4 ý) và gọi API tạo Ticket trực tiếp vào `Module 2.2`. | • Tự động hóa khâu trực tư vấn sơ bộ ngoài giờ hành chính (`20h – 24h` & cuối tuần) dựa trên chính kho dữ liệu chuẩn đã tích lũy từ Nhóm 1. | • **Out-of-scope:** Chỉ chạy trên kênh Website (`Web-only`), chưa bao gồm đồng bộ omnichannel 2 chiều Zalo OA / Messenger; tách bạch phí setup và chi phí API token LLM hàng tháng. |
| **Module 3.3** | **Client Case Status Portal (`OTP/Code Lookup`) & Lawyer Digital vCard (`QR/NFC`)**<br>• Cổng tra cứu `/tra-cuu-ho-so`: Khách nhập `case_code` + xác thực mã PIN/OTP để xem thanh tiến độ 5 mốc xử lý vụ việc & ghi chú cập nhật từ Luật sư.<br>• Trang Digital Profile `/luat-su/[slug]/card` tối ưu mobile kèm file `.vcf` (vCard lưu danh bạ 1 chạm), mã QR động và tương thích ghi lên thẻ cứng `NFC` (như `VicoNext NFC`). | • Nâng cao trải nghiệm minh bạch cho hợp đồng B2B/giá trị lớn và kết nối O2O tại hội thảo pháp lý. | • Không lưu trữ tài liệu hồ sơ mật nhạy cảm của vụ án trên cổng tra cứu public; không bao gồm ký số hợp đồng điện tử (`e-Signature`). |

---

## PHẦN III. LỘ TRÌNH KỸ THUẬT THEO AGILE SPRINT & KIẾN TRÚC MỞ RỘNG

```mermaid
flowchart LR
    subgraph SP1["SPRINT 1 (14 Ngày công) — Core Website & SEO/GEO"]
        M11["Module 1.1<br/>Adaptive UI & Landing Pages"]
        M12["Module 1.2<br/>Structured CMS & WebP"]
        M13["Module 1.3<br/>JSON-LD, /llms.txt, Sitemap, 301"]
    end

    subgraph SP2["SPRINT 2 (12 Ngày công) — Core Web App & Attribution"]
        M21["Module 2.1<br/>Client Intake Stepper App"]
        M22["Module 2.2<br/>Lawyer PWA & Push/Telegram"]
        M23["Module 2.3<br/>Attribution & GA4 Events"]
    end

    subgraph SP3["SPRINT 3+ (Tùy chọn Mở rộng) — Add-on Web Apps"]
        M31["Module 3.1<br/>Legal Calculators"]
        M32["Module 3.2<br/>RAG AI Assistant 24/7"]
        M33["Module 3.3<br/>Client Portal & vCard/NFC"]
    end

    SP1 -->|"Go-live Web mới, Index Google/AI<br/>& giữ 100% SEO cũ"| SP2
    SP2 -->|"Dữ liệu chuyển đổi thực tế<br/>quyết định module lắp thêm"| SP3
```

### Yêu cầu thiết kế Điểm chờ Mở rộng & Tách rời Module (`Decoupled Extensibility Hooks`) ngay từ Sprint 1:
1. **Database & Content Schema:** Mọi bản ghi `Service`, `Article`, `FAQ`, `Lawyer` ở Sprint 1 lưu tách trường rõ ràng (không trộn cứng HTML rác) để các đợt sau có thể đưa thẳng vào pipeline Vector Embedding của `Module 3.2 (RAG AI)` mà không phải biên tập lại dữ liệu.
2. **UI Trigger Abstraction:** Toàn bộ các nút CTA *"Đặt lịch tư vấn"* trên giao diện Sprint 1 gọi qua một hàm/sự kiện trung tâm (VD: `openConsultationModal({ practiceArea, sourcePath })`) — nếu chỉ chọn Nhóm 1 thì mở Form cơ bản; nếu tích chọn `Module 2.1` thì mount `Intake Stepper Web App` vào đúng hook đó mà không phải sửa lại từng trang giao diện.
3. **Module Independence (Lắp ghép lẻ không phụ thuộc cứng):** Các module từ `2.1` đến `3.3` phải được thiết kế độc lập để Ban Giám đốc có thể tích chọn bất kỳ tổ hợp nào (ví dụ: chọn triển khai `2.1 + 2.2` để tiếp nhận & báo khách ngay nhưng tạm hoãn `2.3 - Attribution Dashboard`; khi đó `2.1` vẫn lưu sẵn trường `source_url` vào DB để sau này bật `2.3` lên là đọc được lịch sử ngay).

---

## PHẦN IV. ĐỊNH MỨC CÔNG VIỆC KỸ THUẬT & BẢNG TÍCH CHỌN NGÂN SÁCH TỪNG MODULE

### 4.1. Định Mức `Man-days`, Công Việc Cần Làm & Tiêu Chí Chốt Hoàn Thành (`Definition of Done`)

> *(Bảng này không chứa cột giá — có thể trích xuất trực tiếp gửi cho đội Code / VICO Group để khóa phạm vi công việc và yêu cầu báo giá bóc tách theo từng dòng).*

| Mã Module | Hạng mục Kỹ thuật | Số ngày công dự kiến | Công việc cần làm *(Technical Scope & Definition of Done — Tiêu chí chốt hoàn thành)* |
|:---:|---|:---:|---|
| **1.1** | Adaptive UI/UX, 5–6 Service Pages, 7 Lawyer Profiles, Top Bar | 7 ngày công | • **Công việc kỹ thuật:** Thiết kế `Adaptive UI/UX` (thanh đáy `Sticky Bottom Bar` trên Mobile chống đè widget; `QR Zalo Modal`, `Sticky TOC` & nút tải `PDF Company Profile` trên PC); dựng chuẩn semantic `H1–H3` cho Homepage 9 khối, Giới thiệu, Liên hệ, 5–6 Service Landing Pages 8 khối, 7 trang Lawyer Profile & Top Notification Bar tự ẩn theo `expired_at`.<br>• **Chốt hoàn thành (`DoD`):** Render chuẩn responsive trên Mobile (`360px+`) & Desktop (`1280px+`), tải được PDF Hồ sơ năng lực, `0` broken links MXH, xóa toàn bộ banner dịch vụ PNG tĩnh chết tương tác và slug lỗi `*-vs-bui-xuan-lai`. |
| **1.2** | Structured CMS Fields, On-page Video+Transcript, WebP/Cache | 4 ngày công | • **Công việc kỹ thuật:** Cấu hình `CMS` tách trường chuẩn GEO (`direct_answer_summary`, `judicial_perspective`, `body_html`, `faq_items[]`, `author_lawyer_id`); tích hợp `On-page Video Player + Transcript`; pipeline tự nén ảnh `WebP/AVIF` + `loading="lazy"` + HTTP `Cache-Control` (`max-age > 0`); validate chặn paste raw `URL` vào `<title>`/`slug`.<br>• **Chốt hoàn thành (`DoD`):** CRUD bài viết + video hiển thị đúng khuôn kèm thẻ Luật sư cuối bài; tổng payload trang chủ lần đầu `< 1.2 MB`, tải lại từ cache `< 100 KB`; `0` lỗi `HTTP 500` trên Network/Console. |
| **1.3** | Dynamic `JSON-LD Graph`, `/llms.txt`, Dynamic Sitemap, `301` Map | 3 ngày công | • **Công việc kỹ thuật:** Render tự động đồ thị `Schema JSON-LD` (`LegalService`, `LocalBusiness` có `disambiguatingDescription`, `Attorney` có `sameAs`, `FAQPage`, `Article`, `BreadcrumbList`); xuất động `/llms.txt` & `/sitemap.xml`; chuẩn hóa `robots.txt` + pagination `canonical`; cấu hình bảng `HTTP 301 Redirect` cho 28 `URL` cũ & trả `404/410` chuẩn.<br>• **Chốt hoàn thành (`DoD`):** Pass `100%` *Google Rich Results Test* không lỗi; đăng bài mới tự cập nhật `sitemap.xml`; test tự động 28/28 `URL` cũ trả đúng mã `301` về đích mới (không còn lỗi `302` Soft-404 về `/`). |
| **2.1** | Client Intake & Booking Stepper Web App + File Upload + Turnstile | 4 ngày công | • **Công việc kỹ thuật:** Lập trình `SPA Stepper / Drawer` 3 bước không reload trang (chọn `practice_area` ➔ `case_stage`/`is_urgent` & upload ảnh/`PDF` từ điện thoại ➔ chọn kênh tư vấn, khung giờ & SĐT không bắt buộc Email); tích hợp `Cloudflare Turnstile` + `IP Rate-limit`; sinh `ticket_code` & render động Checklist hồ sơ.<br>• **Chốt hoàn thành (`DoD`):** Hoàn tất thao tác đặt lịch + đính kèm tệp trên di động `< 30 giây`; chặn upload file thực thi độc hại (`.exe`, `.aspx`, `.php`, `.js`) & chống spam bot; lưu kèm `source_url`. |
| **2.2** | Lawyer Workspace `PWA` + `Web Push VAPID` / `Telegram Bot` + 4-Stage Pipeline | 6 ngày công | • **Công việc kỹ thuật:** Xây dựng ứng dụng nội bộ chuẩn `PWA` (`manifest.json`, `Service Worker`, cài ra màn hình chính `iOS/Android` & Desktop, tối đa 10 users); bắn thông báo bất đồng bộ `0đ/tháng` qua `Web Push (VAPID) + Telegram Bot Webhook + Email`; màn hình xử lý Ticket 1 chạm (`tel:`, `zalo.me`), 4 trạng thái (`NEW`, `IN_PROGRESS`, `WON`, `LOST`) & xuất `Excel/CSV`.<br>• **Chốt hoàn thành (`DoD`):** Cài được icon `PWA` trên điện thoại; độ trễ thông báo từ lúc khách bấm Gửi đến máy Luật sư `< 5 giây`; chuyển trạng thái và xuất `Excel` UTF-8 chuẩn tiếng Việt. |
| **2.3** | Attribution Dashboard + `GA4` Custom Events & Source Tracking | 2 ngày công | • **Công việc kỹ thuật:** Gắn event listener ghi nhận `click_call`, `click_zalo`, `submit_intake_ticket` kèm metadata `{ page_path, practice_area, device_type }`; đẩy DataLayer sang `GA4` & kết nối `Search Console`; dựng màn hình thống kê Top bài viết/trang dịch vụ tạo chuyển đổi & tỷ lệ chốt `WON`.<br>• **Chốt hoàn thành (`DoD`):** Sự kiện bắn chính xác trên `GA4 DebugView` và bảng thống kê nội bộ truy vết đúng `100%` bài viết gốc phát sinh liên hệ. |
| **3.1** | *(Add-on)* Legal Calculators (NQ 326, BLDS) & 60s Diagnostic Tree | 4 ngày công | • **Công việc kỹ thuật:** Lập trình state-machine tính toán theo công thức pháp luật cố định (Án phí `NQ 326/2016`, Chia thừa kế `Điều 644, 651 BLDS 2015`, thuế phí sang tên đất) & cây quyết định 5 câu chẩn đoán hồ sơ 60s; nút truyền JSON thông số thẳng sang `Module 2.1` & nút chia sẻ Zalo.<br>• **Chốt hoàn thành (`DoD`):** Pass `100%` bộ test cases đối chiếu công thức của Luật sư; chuyển tiếp mượt dữ liệu đã tính vào luồng đặt lịch không phải nhập lại. |
| **3.2** | *(Add-on)* Closed-Domain RAG AI Assistant 24/7 + Auto-Summary | 8 ngày công | • **Công việc kỹ thuật:** Tích hợp `Chat Widget AI` kiến trúc `Closed-Domain RAG` (chỉ truy xuất trên tập dữ liệu đã duyệt của Nhóm 1); khóa `System Prompt` & keyword guardrails chống bịa điều luật/hứa thắng kiện; dùng `Structured Output` tự tóm tắt hội thoại & gọi API tạo Ticket vào `Module 2.2`.<br>• **Chốt hoàn thành (`DoD`):** Pass `30/30` kịch bản red-team pháp lý (từ chối đúng khi vượt phạm vi tài liệu, luôn trích link nguồn) và tự sinh Ticket tóm tắt chính xác. |
| **3.3** | *(Add-on)* Client Case Tracker (`OTP`) & Lawyer Digital vCard/NFC | 4 ngày công | • **Công việc kỹ thuật:** Xây dựng route `/tra-cuu-ho-so` xác thực bằng `case_code + PIN/OTP` hiển thị tiến độ 5 bước đồng bộ từ `Module 2.2`; xây dựng trang Digital Profile `/luat-su/[slug]/card` xuất file `.vcf` lưu danh bạ 1 chạm, mã `QR` động & tương thích ghi thẻ `NFC`.<br>• **Chốt hoàn thành (`DoD`):** Tra cứu đúng tiến độ trên Mobile bảo mật mã khách hàng; quét `QR`/chạm `NFC` nạp chuẩn file `vCard` trên cả iOS & Android. |

---

### 4.2. Bảng Tích Chọn Từng Module & Cộng Dồn Ngân Sách *(Đồng bộ 1-1 với Bản Trình Giám Đốc)*

> **Căn cứ tham chiếu nội bộ:** Mốc `Số ngày công dự kiến` dưới đây là **con số tham chiếu duy nhất** cho từng Module (khi tính toán đã cộng gộp sẵn dự phòng phát sinh chỉnh sửa UI, tích hợp & kiểm thử), áp theo mặt bằng năng suất ứng dụng AI Coding + tận dụng Core CMS sẵn có (`~0.95 – 1.1 triệu VNĐ / ngày công` ở phân khúc Web Agency SME; mức sàn Team Dev độc lập ghi chú nhỏ bên dưới để BrSE nắm biên độ đàm phán).

| Tích chọn & Mã Module | Tên Module Kỹ thuật | Số ngày công dự kiến | Hiệu quả Nghiệp vụ & Giá trị Kỹ thuật mang lại | Chi phí do AI dự kiến *(chỉ mang tính chất tham khảo)* |
|:---:|---|:---:|---|:---:|
| **`[x]` 1.1**<br>*(Cơ bản)* | Adaptive UI/UX, 5–6 Service Landing Pages & 7 Lawyer Profiles | 7 ngày công | Chuẩn hóa hành trình chuyển đổi Mobile/PC, xóa dead-click dịch vụ, định vị rõ uy tín đội ngũ Luật sư ngay từ 5 giây đầu. | **6,5 triệu VNĐ**<br>*(Sàn Dev độc lập: ~4,5tr)* |
| **`[x]` 1.2**<br>*(Cơ bản)* | Structured Content CMS, On-page Video+Transcript & WebP Pipeline | 4 ngày công | Chuẩn hóa dữ liệu đầu vào có `Information Gain` cao cho GEO, giữ khách xem video tại trang, tối ưu tải trang `< 1.2 MB` & xóa lỗi `HTTP 500`. | **4 triệu VNĐ**<br>*(Sàn Dev độc lập: ~2,8tr)* |
| **`[x]` 1.3**<br>*(Cơ bản)* | Automated `JSON-LD Entity Graph`, `/llms.txt`, Dynamic Sitemap & `301` | 3 ngày công | Xóa triệt để lỗi AI nhầm thực thể *Pandora Papers*, tự động hóa index Google/AI và bảo toàn `100%` thứ hạng từ 28 URL cũ. | **2,5 triệu VNĐ**<br>*(Sàn Dev độc lập: ~1,8tr)* |
| **`[ ]` 2.1**<br>*(Cần thiết)* | Client Interactive Intake & Booking Stepper Web App (30s) | 4 ngày công | Tăng tỷ lệ để lại SĐT trên di động nhờ UX bấm chọn nhanh không ép Email, thu sẵn ảnh hồ sơ & phân loại độ khẩn trước khi gọi. | **4 triệu VNĐ**<br>*(Sàn Dev độc lập: ~2,8tr)* |
| **`[ ]` 2.2**<br>*(Cần thiết)* | Lawyer Workspace `PWA` & Real-time Push (`Web Push / Telegram` 0đ) | 6 ngày công | Rút thời gian Luật sư phản hồi khách xuống `5 – 15 phút` ngay trên di động, quản lý 4 trạng thái tập trung không tốn phí thuê bao CRM. | **6 triệu VNĐ**<br>*(Sàn Dev độc lập: ~4,2tr)* |
| **`[ ]` 2.3**<br>*(Cần thiết)* | Conversion Attribution Dashboard & `GA4` Custom Event Tracking | 2 ngày công | Truy vết chính xác bài viết/trang dịch vụ nào tạo ra cuộc gọi, lượt bấm Zalo và hợp đồng thực tế để tối ưu chiến lược nội dung. | **2 triệu VNĐ**<br>*(Sàn Dev độc lập: ~1,5tr)* |
| **`[ ]` 3.1**<br>*(Mở rộng)* | Self-Service Legal Calculators (NQ 326, BLDS) & 60s Diagnostic App | 4 ngày công | Công cụ tương tác kéo organic traffic & viral share qua Zalo, tự động làm nóng và lọc khách có tài sản tranh chấp rõ ràng. | **4 triệu VNĐ**<br>*(Sàn Dev độc lập: ~2,8tr)* |
| **`[ ]` 3.2**<br>*(Mở rộng)* | Citation-Locked Closed-Domain RAG AI Intake Assistant 24/7 | 8 ngày công | Tự động trực giải đáp sơ bộ khung giờ đêm (`20h – 24h`) từ dữ liệu chuẩn Nhóm 1 và đẩy phiếu tóm tắt sang `Module 2.2`. | **8,5 triệu VNĐ**<br>*(Sàn Dev độc lập: ~6tr)* |
| **`[ ]` 3.3**<br>*(Mở rộng)* | Client Case Status Portal (`OTP`) & Lawyer Digital vCard (`QR/NFC`) | 4 ngày công | Minh bạch tiến độ xử lý giúp tăng tỷ lệ chốt hợp đồng lớn/B2B, giảm 70% tin nhắn hỏi tiến độ lặp lại & hỗ trợ kết nối hội thảo O2O. | **4,5 triệu VNĐ**<br>*(Sàn Dev độc lập: ~3,2tr)* |
| **TỔNG CỘNG** | **Cộng dồn theo đúng tổ hợp các Module được tích chọn `[x]`** | **`= Tổng ngày công`** | *Triển khai cuốn chiếu theo các Module được phê duyệt* | **`= Tổng các dòng [x]`** |

#### Minh họa cộng dồn theo tổ hợp tích chọn thực tế & Chi phí vận hành (`OPEX`):
- **Tổ hợp Nền móng bắt buộc (`[x] 1.1 + 1.2 + 1.3` — `14 ngày công`):** Chi phí AI dự kiến tham khảo **`13 triệu VNĐ`**.
- **Tổ hợp Chọn lọc đón & chốt khách ngay (`[x] 1.1 + 1.2 + 1.3 + 2.1 + 2.2`, tạm hoãn `2.3` — `24 ngày công`):** Chi phí AI dự kiến tham khảo cộng dồn **`23 triệu VNĐ`** *(nếu bật thêm `2.3` là **`26 ngày công` | `25 triệu VNĐ`**; trọn bộ cả 9 Module là **`42 ngày công` | `42 triệu VNĐ`**)*.
- **Chi phí vận hành định kỳ (`OPEX` tách riêng):** Cloud Hosting/VPS + Domain + SSL khoảng **`3 – 6 triệu VNĐ / năm`**. Các module `1.1 -> 2.3` và `3.1, 3.3` có phí thuê bao phần mềm/thông báo hàng tháng = **`0đ / tháng`** *(chỉ `Module 3.2 - RAG AI` khi bật mới phát sinh chi phí LLM token theo lưu lượng thực tế)*.

---

## PHẦN V. CHECKLIST NGHIỆM THU KỸ THUẬT THEO TỪNG MODULE ĐƯỢC TÍCH CHỌN

> Ban Giám đốc phê duyệt tích chọn Module nào ở Bảng 4.2 thì đội dự án áp dụng đúng các tiêu chí nghiệm thu của Module đó trước khi ký biên bản bàn giao:

- [ ] **`[Module 1.1]` Adaptive UX & Landing Pages:** Kiểm tra trên iPhone/Android (`Sticky Bottom Bar` không bị che khuất, 5–6 trang dịch vụ & 7 hồ sơ luật sư hiển thị đủ khối chuẩn `H1–H3`) và trên Desktop (`QR Zalo` quét đúng, nút tải `PDF Hồ sơ năng lực` hoạt động, `0` broken social links).
- [ ] **`[Module 1.2]` Structured CMS & Media Pipeline:** Mở DevTools tab Network không có bất kỳ request nào lỗi `4xx/5xx` (xóa hoàn toàn lỗi `HTTP 500` WebP cũ); ảnh trả định dạng `WebP/AVIF` có `Cache-Control max-age > 0`; trang chủ `< 1.2 MB`; video phát trực tiếp trên trang kèm transcript không đẩy văng sang YouTube.
- [ ] **`[Module 1.3]` SEO/GEO Schema & `301` Migration:** Pass `100%` trên *Google Rich Results Test* (`LegalService`, `Attorney`, `FAQPage`, `Article`, `BreadcrumbList`); `/sitemap.xml` và `/llms.txt` trả `200 OK` tự cập nhật khi đăng bài mới; test 28/28 `URL` cũ trả đúng `HTTP 301` về đích mới (không còn lỗi `302` Soft-404).
- [ ] **`[Module 2.1]` Client Intake Stepper Web App:** Hoàn tất đặt lịch + đính kèm ảnh từ điện thoại `< 30 giây` (không bắt buộc Email); chặn upload file thực thi độc hại (`.exe`, `.php`, `.aspx`, `.js`); `Turnstile`/Rate-limit chặn spam hoạt động đúng; lưu chính xác `source_url`.
- [ ] **`[Module 2.2]` Lawyer Workspace `PWA` & Real-time Push:** Cài thành công icon `PWA` ra màn hình chính iOS & Android; đo độ trễ từ lúc khách bấm Gửi đến lúc điện thoại Luật sư nổ chuông `Telegram / Web Push` đạt `< 5 giây`; đổi 4 trạng thái & xuất `Excel/CSV` tiếng Việt UTF-8 không lỗi font.
- [ ] **`[Module 2.3]` Conversion Attribution & `GA4`:** Sự kiện `click_call`, `click_zalo`, `submit_intake_ticket` bắn đúng lên `GA4 DebugView` và màn hình thống kê nội bộ truy vết đúng bài viết/trang dịch vụ gốc.
- [ ] **`[Module 3.1 / 3.2 / 3.3]` Add-on Modules *(chỉ nghiệm thu khi được tích chọn)*:** Pass `100%` bảng test công thức pháp lý (`3.1`), pass `30/30` câu hỏi red-team khóa nguồn không bịa luật (`3.2`), hoặc xác thực đúng mã OTP tra cứu tiến độ & nạp chuẩn file `vCard` trên điện thoại (`3.3`).
