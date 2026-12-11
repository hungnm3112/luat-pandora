# Yêu Cầu Gốc Dự Án (Bước 0 — Đã Chốt): Tái Cấu Trúc Website & Tích Hợp Hệ Sinh Thái Số VICO Group Cho Công Ty Luật TNHH Pandora

> **Trạng thái:** `ĐÃ CHỐT LOGIC GỐC (11/12/2026)`
> **Nguồn tham chiếu:** Khảo sát & kiểm chứng độc lập trên `https://pandoralegal.com/` (`md/1..4_*.md`) cùng Đề án Tư vấn Chiến lược (`md/5_de_xuat_dot_pha_handoff.md`).

---

## 1. Bối cảnh Doanh nghiệp & Quyết định Mô hình Công nghệ — Đối tác

### 1.1. Chân dung & Đặc thù Vận hành của Chủ đầu tư
- **Đơn vị sử dụng:** **Công ty Luật TNHH Pandora (`LUẬT PANDORA`)** — Đoàn Luật sư TP. Hà Nội.
  - **Văn phòng giao dịch:** Tầng 7, 72B Nguyễn Khang, P. Yên Hòa, Hà Nội | **Trụ sở:** Thôn Quan Âm, xã Phúc Thịnh, Hà Nội.
  - **Hotline / Zalo chính thức:** `0837 188 888` · `0902 160 777`.
- **Quy mô & Tài sản thương hiệu cốt lõi:**
  - Mô hình công ty luật tinh gọn (**~7 nhân sự chuyên môn** trên hệ thống, thuộc phân khúc văn phòng 5–10 luật sư), dẫn dắt bởi Giám đốc **LS. Bùi Xuân Lai** (*Nguyên Thẩm phán, Chánh tòa TAND tỉnh Nam Định, >30 năm kinh nghiệm xét xử*) cùng đội ngũ luật sư cộng sự (**LS. Trần Hoàng Mỹ Linh**, **LS. Vũ Tiến Đức**, **LS. Phí Thanh Long**, **LS. Ngô Thanh Quảng**, **LS. Đào Xuân Tiến**) và Trợ lý luật sư (**Dương Thị Diễm Quỳnh**).
  - **Ràng buộc thực tế:** Văn phòng **không có nhân sự IT nội bộ** và không có phòng Marketing/Telesales chuyên trách toàn thời gian. Mọi giải pháp phải dễ quản trị, chi phí duy trì minh bạch, tốn tối đa **2.5 – 3 giờ vận hành/tuần** của nội bộ văn phòng.
- **5 Lĩnh vực pháp lý mũi nhọn:** (1) Đất đai & Tài sản; (2) Thừa kế & Di chúc; (3) Doanh nghiệp & Thương mại; (4) Hình sự; (5) Dân sự & Hôn nhân gia đình *(kèm mảng Đào tạo & Hội thảo pháp lý)*.

### 1.2. Quyết định Chiến lược về Nền tảng & Đối tác Triển khai (`[Đã chốt]`)
- **Đơn vị thực hiện:** **VICO Group** (`vicogroup.vn` / `web.vicogroup.vn` — đơn vị đang vận hành website hiện tại và sở hữu hệ sinh thái đồng bộ: *Thiết kế Web chuẩn SEO/Schema & Web App theo yêu cầu*, *`VICO AI Chatbot`*, *`VICO AI CRM`* và *Danh thiếp thông minh `VicoNext NFC`*).
- **Quyết định Kiến trúc Kỹ thuật:**
  - **KHÔNG yêu cầu VICO Group viết lại bằng ngôn ngữ trái sở trường (`Node.js`)** để tránh đội chi phí gia công mới, tránh rủi ro đứt gãy tích hợp với `VICO AI CRM` và đảm bảo VICO chịu trách nhiệm bảo hành – bảo trì trọn vòng đời cho văn phòng luật không có IT riêng.
  - **BẮT BUỘC yêu cầu VICO nâng cấp khỏi bộ khung cũ (`ASP.NET MVC 5.3 / .NET Framework 4.0` đời cũ)** lên **nền tảng thế hệ mới của VICO (`.NET Core / .NET 8+` hoặc Core CMS bản mới nhất hỗ trợ gốc WebP, Schema động & REST API)**, đồng thời quản trị hợp đồng bằng **Bộ Tiêu chí Nghiệm thu Đầu ra Kỹ thuật & Nghiệp vụ (Output-Driven SLA)**.

---

## 2. Nỗi đau & Điểm nghẽn Thực tế Đã Kiểm chứng (Pain Points)

1. **Sai lệch định vị & Thiếu công cụ tương tác giữ chân khách hàng hiện đại:**
   - Website hiện giống một trang báo tổng hợp tin tức (`LSVN`, `Chinhphu.vn`) và thông báo nghỉ lễ trùng lặp; **hoàn toàn không có trang Dịch vụ** (khối dịch vụ trên trang chủ chỉ là 4 tấm ảnh PNG tĩnh không bấm được).
   - Chưa có tiện ích tự tra cứu tức thì theo thói quen Internet năm 2026 (khách muốn tự tính tạm ứng án phí, ước tính phí sang tên sổ đỏ, mô phỏng chia thừa kế, chẩn đoán hồ sơ hoặc xem hướng dẫn khẩn cấp hình sự 24h đầu trước khi để lại SĐT).
2. **Thiết kế mới chỉ dừng ở "co giãn khung (`Responsive`)", chưa phân tách hành vi `Mobile` vs `PC` (`Adaptive UX`):**
   - **Trên Điện thoại (~80% khách Cá nhân: Đất đai, Thừa kế, Ly hôn, Hình sự):** Chữ bị đúc cứng trong ảnh PNG nên thu nhỏ không đọc được; trang dài nhiều slider; nguy cơ cụm 3 nút nổi góc phải đè chồng lên bong bóng `AI Chatbot` che khuất màn hình.
   - **Trên Máy tính / PC (~60% khách Doanh nghiệp SME: Pháp chế tháng, Hợp đồng, Đầu tư):** Thiếu tài liệu chốt niềm tin B2B (nút tải PDF Hồ sơ năng lực công ty, bảng gói pháp chế doanh nghiệp), nút gọi `tel:` gây lỗi chọn ứng dụng trên Windows thay vì hiện mã QR Zalo quét nhanh.
3. **Thất thoát khách hàng ngoài giờ hành chính & Quản lý đầu mối rời rạc:**
   - Form liên hệ cũ ép nhập `Email (*)` gây rớt khách cá nhân, thiếu phân loại lĩnh vực/mức độ khẩn và thiếu cam kết bảo mật.
   - Khách hỏi qua Điện thoại, 2 số Zalo, Web Form bị phân mảnh; không có trợ lý hỏi đáp sàng lọc 24/7 và không có CRM gom lead tập trung để theo dõi tỷ lệ ký hợp đồng.
4. **Thế mạnh Đội ngũ Chuyên gia chưa được số hóa đúng tầm:**
   - Hồ sơ Giám đốc (LS. Bùi Xuân Lai) bị đăng nhầm thành bài tin tức ở danh mục ẩn; 5/6 hồ sơ còn lại ở `/co-van-chuyen-gia/` trống `0` chữ giới thiệu; 3 luật sư bị đặt tiêu đề và URL phản cảm kiểu `"A vs Bùi Xuân Lai"` (bị Google bốc thẳng lên Sitelinks).
5. **Nợ kỹ thuật SEO truyền thống & AI Search (GEO) trên bản CMS `.NET 4.0` cũ:**
   - **`0` dữ liệu có cấu trúc (`JSON-LD / Microdata / RDFa = 0`)** trên toàn site ➔ Google AI Overview đang nhầm *Công ty Luật TNHH Pandora* với *Hồ sơ Pandora (Pandora Papers)*.
   - **`0` thẻ `H1–H6`** trên toàn bộ 4 trang đích chính (Trang chủ, Đội ngũ, Kiến thức, Liên hệ); `<title>` và `<meta description>` trang chủ chỉ có 2 chữ `"Luật Pandora"`; lỗi chính tả `<title>` `"Cố vấn chyên gia"`; lỗi dán URL ngoài vào `<title>` và `slug`.
   - Dù khung đầu hiển thị nhanh trên Wi-Fi (`LCP ~1.58–1.92s`), mọi trang đều bị **lỗi `HTTP 500` ngầm** ở bộ nén ảnh `WebP`, kết hợp `95.1%` ảnh trang chủ thiếu `loading="lazy"` và `TTL Cache = 0s`, làm tải ngầm `~7.3 MB` ảnh PNG mỗi lượt mở trang chủ. `sitemap.xml` tạo tĩnh thủ công từ `11/02/2026` không tự cập nhật; lỗi Soft-404 (`302` về `/`); link Facebook/TikTok/YouTube đều đang trỏ sai về trang chủ MXH chung.

---

## 3. Mục tiêu Cốt lõi & Phạm vi Giải pháp Đặt hàng VICO Group (System Objectives)

1. **Trụ cột 1 — Nâng cấp Kiến trúc Web Chuyển đổi & Trải nghiệm Đa thiết bị (`Adaptive UX: Mobile B2C vs PC B2B`):**
   - Áp dụng Menu 7 mục + CTA `[Đặt lịch tư vấn]`, Trang chủ 9 khối (dải thông báo nghỉ lễ tự ẩn khi hết hạn), 5–6 Trang Dịch vụ chuẩn 8 khối kèm **Tình huống Thực chiến Ẩn danh (Case Snapshots)** & **Minh bạch Phương thức Tính phí**, chuẩn hóa 7 Hồ sơ Luật sư.
   - **Giao diện Mobile:** Gom toàn bộ nút nổi thành **1 thanh `Sticky Bottom Bar` duy nhất** (`Gọi ngay` | `Zalo` | `Hỏi Trợ lý AI` | `SOS Khẩn`) chống đè giao diện; tiện ích hiển thị dạng bấm chọn từng bước (`Stepper`); bài dài thu gọn bằng `Accordion`.
   - **Giao diện PC:** Bố cục 2 cột có Mục lục neo (`Sticky TOC`), hiển thị **Mã QR Zalo quét nhanh**, nút **Tải PDF Hồ sơ Năng lực Pháp lý Pandora** cho khách hàng doanh nghiệp và khung chat AI mở rộng.
2. **Trụ cột 2 — Cấu hình `VICO AI Chatbot` làm "Trợ lý Tiếp nhận & Sàng lọc Pháp lý 24/7 Khóa Nguồn Kiểm Chứng":**
   - Giải đáp tức thì câu hỏi thủ tục thường gặp 24/7, cấp Checklist giấy tờ, hỏi 3 tiêu chí sàng lọc (*Lĩnh vực – Tình trạng hồ sơ/Độ khẩn – SĐT/Zalo & Giờ gọi lại*) và đẩy bản tóm tắt sang CRM.
   - **3 chốt chặn đạo đức nghề luật bắt buộc:** (1) Khóa cứng `Knowledge Base` chỉ trong tài liệu Luật sư Pandora đã duyệt; (2) Chặn tuyệt đối suy diễn điều luật ngoài luồng hoặc cam kết thắng kiện; (3) Hiển thị rõ cam kết bảo mật thông tin ban đầu & tuyên bố miễn trừ trách nhiệm.
3. **Trụ cột 3 — Phát triển Cụm Tiện ích Pháp lý Tương tác (`Web App Mini-Tools`) & Đa phương tiện trên Web:**
   - Công cụ **Tính nhanh Tạm ứng Án phí (NQ 326)**, **Mô phỏng Chia Thừa kế (BLDS 2015) / Phí sang tên Sổ đỏ** (miễn phí 15 giây, nút gửi kết quả vào Chatbot/CRM hoặc chia sẻ Zalo gia đình).
   - Trắc nghiệm **Chẩn đoán Độ sẵn sàng Hồ sơ 60 giây** (theo kinh nghiệm xét xử thực tiễn) & Chế độ **`SOS Hình sự / Tạm giữ Khẩn cấp`** (cẩm nang 24h đầu + cảnh báo khẩn).
   - Xem **Video Pháp lý Ngắn ngay trên Web** (có mục lục thời gian + transcript, không bị đẩy văng sang YouTube), nút **Nghe bài viết bằng giọng đọc (Audio)** và **Cổng Tra cứu Tiến độ Hồ sơ (`Track My Case`)** bằng Mã vụ việc đồng bộ từ CRM.
4. **Trụ cột 4 — Triển khai `VICO AI CRM` Tinh gọn (5 bước) + Danh thiếp `VicoNext NFC` + Xóa 100% Nợ Kỹ thuật SEO/GEO:**
   - **`VICO AI CRM` rút gọn riêng cho ~7 nhân sự:** Tự gom lead đa kênh (Web, AI Chatbot, Mini-Tools, Zalo OA `0837 188 888`, Fanpage, Thẻ NFC) vào phễu 5 bước (*Mới ➔ Đã gọi sơ bộ ➔ Hẹn hồ sơ/Báo phí ➔ Đã ký HĐ ➔ Chăm sóc định kỳ*), báo tin real-time về điện thoại Trợ lý & Luật sư chuyên trách.
   - **7 Thẻ `VicoNext NFC`:** Kết nối 1 chạm tại hội thảo/Tòa án mở thẳng Hồ sơ Số Luật sư trên web và lưu liên hệ khách về CRM.
   - **SLA Nghiệm thu Kỹ thuật Nền tảng Mới:** Nâng cấp core CMS thế hệ mới, sửa dứt điểm lỗi `HTTP 500` WebP & Cache `TTL` (giảm trang chủ từ `7.3 MB` PNG xuống `< 800 KB` WebP), gắn đủ `H1–H3`, xuất tự động **Đồ thị `Schema JSON-LD`** (`LegalService`, `LocalBusiness`, `Attorney`, `FAQPage`, `Article` xóa nhầm lẫn *Pandora Papers*), `sitemap.xml` động, **Redirect `301` 100%** cho 21 bài viết gốc + 7 URL nhân sự cũ, cài đặt `GA4`, `GSC`, `Microsoft Clarity` & `Meta Pixel`.

---

## 4. Luồng Nghiệp vụ Khép kín (End-to-End Pipeline)

1. **Thu hút Đa kênh (Online & Offline):** Khách hàng tìm thấy Pandora qua Google Search / Maps (`72B Nguyễn Khang`), qua câu trả lời trích dẫn từ AI Search (nhờ `Schema JSON-LD`), qua quảng cáo Google/Meta hoặc chạm thẻ **`VicoNext NFC`** của 7 luật sư tại sự kiện/buổi gặp.
2. **Tương tác Thích ứng Thiết bị (`Adaptive Engagement`):**
   - Khách Cá nhân trên **Mobile** bấm dùng nhanh Công cụ Tính án phí / Mô phỏng thừa kế / Chẩn đoán hồ sơ 60s / Nút `SOS Hình sự` hoặc xem Video ngắn, thao tác 1 ngón cái trên thanh `Sticky Bottom Bar`.
   - Khách Doanh nghiệp trên **PC** xem Hồ sơ chuyên gia, Tình huống thực chiến, tải PDF Hồ sơ năng lực công ty hoặc quét mã QR Zalo / gõ câu hỏi chi tiết vào khung chat.
3. **Giải đáp Sơ bộ & Sàng lọc 24/7 (`VICO AI Chatbot`):** Trợ lý AI trả lời thủ tục từ kho tri thức đã kiểm duyệt, gửi Checklist giấy tờ cần chuẩn bị, thu thập thông tin phân loại và SĐT/Zalo kèm xác nhận bảo mật.
4. **Điều phối Tức thì (`VICO AI CRM`):** Hệ thống tự động tạo hồ sơ Lead kèm thông số bảng tính & bản tóm tắt đoạn chat AI, gắn cờ lĩnh vực/mức độ khẩn và bắn thông báo tới điện thoại Trợ lý + Luật sư phụ trách để gọi lại trong 15–30 phút.
5. **Tư vấn Chuyên sâu & Minh bạch Tiến độ (`Case Tracking`):** Luật sư cập nhật trạng thái xử lý trên phễu 5 bước của CRM (< 30 giây); khách hàng đã ký hợp đồng tự tra cứu mốc tiến độ vụ việc minh bạch ngay trên website qua Mã hồ sơ.
