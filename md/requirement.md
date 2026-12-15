# Yêu Cầu Gốc Dự Án (Bước 0 — Đã Chốt & Đồng Bộ 9 Module): Nâng Cấp Website & Web App Chuyển Đổi Cho Công Ty Luật TNHH Pandora

> **Trạng thái:** `ĐÃ CHỐT & ĐỒNG BỘ CHUẨN 9 MODULE (15/12/2026)`
> **Nguồn tham chiếu đồng bộ 1-1:**
> - Báo cáo khảo sát & đo kiểm độc lập trên `https://pandoralegal.com/` (`md/1..4_*.md`).
> - Bản tổng hợp chiến lược bàn giao (`md/5_de_xuat_dot_pha_handoff.md`).
> - Báo cáo trình Giám đốc (`md/6_bao_cao_de_xuat_module_va_du_toan_luat_pandora.md` & `.docx`), Bảng Excel tích chọn ngân sách (`md/6.Bảng tích chọn tính năng và dự toán chi phí - Luật Pandora.xlsx`) và Đặc tả kỹ thuật dành cho Dev / BrSE (`md/7_dac_ta_ky_thuat_module_va_du_toan_danh_cho_dev.md` & `.docx`).

---

## 1. Bối cảnh Doanh nghiệp, Giới hạn Phạm vi & Quyết định Kiến trúc

### 1.1. Chân dung & Đặc thù Vận hành của Chủ đầu tư
- **Đơn vị sử dụng:** **Công ty Luật TNHH Pandora (`LUẬT PANDORA`)** — Đoàn Luật sư TP. Hà Nội.
  - **Văn phòng giao dịch:** Tầng 7, 72B Nguyễn Khang, P. Yên Hòa, Hà Nội | **Trụ sở:** Thôn Quan Âm, xã Phúc Thịnh, Hà Nội.
  - **Hotline / Zalo chính thức:** `0837 188 888` · `0902 160 777`.
- **Quy mô & Tài sản thương hiệu cốt lõi:**
  - Mô hình công ty luật tinh gọn (**~7 nhân sự chuyên môn**, thuộc phân khúc văn phòng 5–10 luật sư), dẫn dắt bởi Giám đốc **LS. Bùi Xuân Lai** (*Nguyên Thẩm phán, Chánh tòa TAND tỉnh Nam Định, >30 năm kinh nghiệm xét xử*) cùng đội ngũ luật sư cộng sự (**LS. Trần Hoàng Mỹ Linh**, **LS. Vũ Tiến Đức**, **LS. Phí Thanh Long**, **LS. Ngô Thanh Quảng**, **LS. Đào Xuân Tiến**) và Trợ lý luật sư (**Dương Thị Diễm Quỳnh**).
  - **Ràng buộc vận hành thực tế:** Văn phòng **không có nhân sự IT nội bộ** và không có phòng Marketing/Telesales chuyên trách toàn thời gian. Mọi giải pháp phải gọn nhẹ, không phát sinh phí thuê bao phần mềm cồng kềnh hàng tháng và tốn tối đa **2 – 2,5 giờ vận hành/tuần** của Trợ lý cùng **10 – 15 phút/tuần** xem báo cáo của Giám đốc.
- **5 Lĩnh vực pháp lý mũi nhọn:** (1) Đất đai & Tài sản; (2) Thừa kế & Di chúc; (3) Doanh nghiệp & Thương mại; (4) Hình sự; (5) Dân sự & Hôn nhân gia đình *(kèm mảng Đào tạo & Hội thảo pháp lý)*.

### 1.2. Ranh giới Phạm vi Dự án & Quyết định Nền tảng Kỹ thuật (`[Đã chốt]`)
- **Ranh giới kênh triển khai (`Web-only Scope`):**
  - Tập trung **100% vào kênh Website & Web App (`https://pandoralegal.com/`)** với mục tiêu cốt lõi duy nhất: **Giúp khách hàng tìm thấy Luật Pandora dễ nhất trên Google / AI và kết nối trực tiếp với Luật sư nhanh nhất (gọi lại trong `5 – 15 phút` đầu) để chốt hợp đồng**.
  - **Không ôm đồm tích hợp đa kênh ngoài web** (chưa bao gồm đồng bộ hội thoại 2 chiều Zalo OA, Facebook Fanpage hay dịch vụ chạy quảng cáo Google/Meta Ads) để kiểm soát gọn chi phí và tiến độ.
- **Đơn vị thực hiện dự kiến & Kiến trúc nền tảng:**
  - **Đối tác kỹ thuật dự kiến:** **VICO Group** (`vicogroup.vn` — đơn vị thiết kế web hiện tại).
  - **Không ép VICO viết lại bằng ngôn ngữ trái sở trường (`Node.js`)**, nhưng **BẮT BUỘC nâng cấp khỏi bản CMS cũ (`ASP.NET MVC 5.3 / .NET Framework 4.0`)** lên nền tảng thế hệ mới (`.NET 8+ / ASP.NET Core` hoặc tương đương hỗ trợ gốc nén ảnh `WebP`, `Schema JSON-LD` động & `REST API`), tách bạch thành **9 Module độc lập** để triển khai cuốn chiếu theo **Agile Sprint** và nghiệm thu theo tiêu chí hoàn thành (`Definition of Done`) của từng Module.
  - Quản trị tiếp nhận khách nội bộ bằng **Sổ tiếp nhận chuẩn `Web App PWA` gọn nhẹ (4 trạng thái) + chuông báo `0đ/tháng` (`Web Push / Telegram Bot / Email`)**, không phụ thuộc phần mềm CRM thuê bao trả phí hàng tháng.

---

## 2. Năm Điểm Nghẽn Thực Tế Đã Kiểm Chứng Trên `pandoralegal.com`

1. **Vận hành như trang tin tức thụ động, thiếu hẳn trang Dịch vụ chốt khách:** Khối dịch vụ trên trang chủ chỉ là 4 tấm ảnh PNG tĩnh không bấm được (`dead-click`); thiếu lộ trình quy trình, nguyên tắc tính phí minh bạch và checklist hồ sơ cho 5 lĩnh vực chủ lực.
2. **Chưa phân tách trải nghiệm Điện thoại (`Mobile B2C`) và Máy tính (`PC B2B`):**
   - **Mobile (~80% khách Cá nhân):** Chữ đúc cứng trong ảnh PNG khó đọc; thiếu thanh thao tác đáy màn hình (`Sticky Bottom Bar`) dễ bấm 1 ngón cái; biểu mẫu liên hệ cũ bắt buộc nhập `Email (*)` làm khách dùng điện thoại ngại điền và thoát trang.
   - **PC (~60% khách Doanh nghiệp):** Nút gọi `tel:` gây lỗi chọn ứng dụng trên Windows thay vì hiện mã `QR Zalo` quét nhanh; thiếu nút **Tải PDF Hồ sơ năng lực công ty (`Company Profile`)** để khách trình lãnh đạo; bài dài thiếu mục lục neo (`Sticky TOC`).
3. **Thế mạnh Đội ngũ 7 Luật sư bị chìm và lỗi hiển thị:** Hồ sơ Giám đốc (LS. Bùi Xuân Lai) nằm nhầm ở mục tin ẩn; 5/6 hồ sơ còn lại trống nội dung; 3 luật sư bị đặt tiêu đề và URL lỗi `"A vs Bùi Xuân Lai"` xuất hiện ngay trên Google Sitelinks; bấm xem Video tư vấn bị đẩy văng hẳn sang YouTube làm mất khách.
4. **Nợ kỹ thuật SEO truyền thống & AI Search (GEO):** Toàn site có **`0` dữ liệu cấu trúc (`JSON-LD = 0`)** khiến Google AI Overview nhầm *Công ty Luật TNHH Pandora* với *Hồ sơ Pandora (Pandora Papers)*; **`0` thẻ `H1–H6`** trên 4 trang đích chính; lỗi `HTTP 500` ngầm ở bộ nén ảnh `format=webp` trên mọi trang kèm `Cache TTL = 0s` khiến trang chủ tải ngầm `~7.3 MB` ảnh PNG; `sitemap.xml` tĩnh bỏ quên từ `11/02/2026`; lỗi Soft-404 (`302` về `/`); link MXH trỏ sai.
5. **Chưa có công cụ đặt lịch nhanh & báo chuông tức thì về điện thoại Luật sư:** Thiếu luồng phân loại vấn đề/độ khẩn và gửi ảnh giấy tờ trong 30 giây, chưa có chuông báo tức thì (`< 5 giây`) lên điện thoại Luật sư và chưa thống kê được bài viết/trang dịch vụ nào thực sự tạo ra khách ký hợp đồng.

---

## 3. Cấu Trúc 9 Module Độc Lập (3 Nhóm) & Bảng Tham Chiếu Ngày Công — Chi Phí

Toàn bộ dự án được chuẩn hóa thành **9 Module độc lập** (có điểm chờ mở rộng `Extensibility Hooks` ngay từ Nhóm 1 để Ban Giám đốc tích chọn linh hoạt từng mục theo từng đợt đầu tư):

| Mã mục | Phân nhóm | Tên hạng mục tính năng (Module) | Số ngày công dự kiến | Chi phí do AI dự kiến *(Tham khảo)* | Tiêu chí chốt hoàn thành cốt lõi (`SLA / DoD`) |
|:---:|:---:|---|:---:|:---:|---|
| **1.1** | **Nhóm 1**<br>*(Cơ bản bắt buộc)* | **Trang chủ mới, 5–6 Trang Dịch vụ & Hồ sơ 7 Luật sư (`Adaptive UX`)** | **7 ngày công** | **6,5 triệu VNĐ** | Chuẩn `H1–H3`; Mobile có `Sticky Bottom Bar`; PC có `QR Zalo`, `Sticky TOC` & nút tải `PDF Hồ sơ năng lực`; thanh nghỉ lễ tự ẩn; `0` link MXH hỏng. |
| **1.2** | **Nhóm 1**<br>*(Cơ bản bắt buộc)* | **Trang quản trị đăng bài theo mẫu chuẩn GEO, Khung Video tại web & Nén `WebP`** | **4 ngày công** | **4 triệu VNĐ** | CMS tách ô tóm tắt nhanh, nhận định xét xử, `FAQ`, gắn Luật sư; xem Video + Transcript ngay trên web; trang chủ `< 1.2 MB` (cache `< 100 KB`); `0` lỗi `HTTP 500`. |
| **1.3** | **Nhóm 1**<br>*(Cơ bản bắt buộc)* | **Nhận diện thương hiệu tự động trên Google/AI (`Schema`, `/llms.txt`) & `301` 28 link cũ** | **3 ngày công** | **2,5 triệu VNĐ** | Pass `100%` Google Rich Results Test (xóa nhầm *Pandora Papers*); tự sinh `/llms.txt` & `/sitemap.xml` động; `28/28` URL cũ chuyển hướng `301` chuẩn. |
| **2.1** | **Nhóm 2**<br>*(Cần thiết)* | **Công cụ cho khách chọn vấn đề, gửi ảnh giấy tờ & Đặt lịch 30 giây (`Web App`)** | **4 ngày công** | **4 triệu VNĐ** | `Stepper` 3 bước không tải lại trang, bỏ ép nhập Email, đính kèm ảnh/`PDF` an toàn, chống spam `Turnstile`, hoàn tất `< 30 giây`, cấp Mã phiếu & Checklist. |
| **2.2** | **Nhóm 2**<br>*(Cần thiết)* | **Sổ tiếp nhận khách trên điện thoại Luật sư (`PWA`) & Báo chuông khách mới (`0đ/tháng`)** | **6 ngày công** | **6 triệu VNĐ** | Cài icon `PWA` lên iOS/Android & PC (tối đa 10 tài khoản); báo chuông `< 5 giây` qua `Web Push / Telegram / Email`; gọi/Zalo 1 chạm; 4 trạng thái & xuất `Excel`. |
| **2.3** | **Nhóm 2**<br>*(Cần thiết)* | **Bảng thống kê bài viết & lĩnh vực mang lại nhiều khách nhất (`GA4` Attribution)** | **2 ngày công** | **2 triệu VNĐ** | Ghi nhận `click_call`, `click_zalo`, `submit_intake` kèm `source_url`; đồng bộ `GA4` & `Search Console`; bảng thống kê nguồn bài viết tạo nhiều hợp đồng nhất. |
| **3.1** | **Nhóm 3**<br>*(Mở rộng lắp sau)* | **Tiện ích khách tự tính Án phí, Thừa kế, Phí sổ đỏ & Tự kiểm tra hồ sơ 60s** | **4 ngày công** | **4 triệu VNĐ** | Tính chính xác `100%` theo công thức cố định (`NQ 326`, `BLDS 2015`, thuế phí đất đai); đẩy thẳng thông số sang `Module 2.1` & chia sẻ Zalo. |
| **3.2** | **Nhóm 3**<br>*(Mở rộng lắp sau)* | **Trợ lý tự động trả lời ban đêm 24/7 (`Closed-Domain RAG AI` khóa nguồn)** | **8 ngày công** | **8,5 triệu VNĐ** | Chỉ đọc từ kho bài viết/FAQ đã duyệt ở Nhóm 1; vượt qua `30/30` câu test an toàn pháp lý (không bịa luật/cam kết thắng kiện); tự tóm tắt đẩy phiếu vào `2.2`. |
| **3.3** | **Nhóm 3**<br>*(Mở rộng lắp sau)* | **Cổng khách xem tiến độ hồ sơ (`OTP`) & Danh thiếp thông minh Luật sư (`vCard/QR/NFC`)** | **4 ngày công** | **4,5 triệu VNĐ** | Tra cứu tiến độ 5 bước qua `Mã vụ việc + OTP` đồng bộ từ `2.2`; trang danh thiếp số `.vcf` / `QR` / tương thích thẻ `NFC` cho 7 Luật sư. |

### Tổng hợp các mốc tổ hợp đầu tư cuốn chiếu:
- **Đợt 1 — Nền móng bắt buộc (`Nhóm 1: 1.1 + 1.2 + 1.3`):** **`14 ngày công` | `13 triệu VNĐ`**.
- **Đợt 1 + Đợt 2 chọn lọc (`Nhóm 1 + 2.1 + 2.2`, tạm hoãn `2.3`):** **`24 ngày công` | `23 triệu VNĐ`** *(lấy đủ cả `2.3` là **`26 ngày công` | `25 triệu VNĐ`**)*.
- **Trọn bộ toàn diện cả 9 Module (`Nhóm 1 + Nhóm 2 + Nhóm 3`):** **`42 ngày công` | `42 triệu VNĐ`**.
- **Chi phí duy trì cố định hàng năm (tách riêng):** Hosting + Tên miền `pandoralegal.com` khoảng **`3 – 6 triệu VNĐ / năm`**; phí phần mềm báo chuông khách mới ở `Module 2.2` = **`0đ / tháng`**.

---

## 4. Luồng Nghiệp Vụ Chuyển Đổi Khép Kín Trên Kênh Website & Web App

1. **Thu hút tự nhiên (`SEO + GEO` — Nhóm 1):** Khách hàng tìm kiếm vấn đề pháp lý trên Google hoặc hỏi công cụ AI (ChatGPT, Gemini, Google AI Overview) ➔ Hệ thống trích dẫn bài phân tích thực tiễn xét xử / Trang Dịch vụ chuẩn `Schema JSON-LD` của Luật Pandora và dẫn khách về `pandoralegal.com`.
2. **Thuyết phục theo đúng thiết bị (`Adaptive UX` — Module 1.1 & 1.2):**
   - Khách Cá nhân trên **Điện thoại** đọc tóm tắt 30s, xem Video tư vấn ngay trên trang (không bị văng sang YouTube) và chạm thanh đáy `Sticky Bottom Bar`.
   - Khách Doanh nghiệp trên **Máy tính** xem Hồ sơ 7 Luật sư, Tình huống thực chiến ẩn danh, tải **PDF Hồ sơ năng lực công ty** hoặc quét mã **QR Zalo**.
3. **Đặt lịch & Sàng lọc nhanh 30 giây (`Client Web App` — Module 2.1):** Khách bấm chọn lĩnh vực, mức độ khẩn, chụp đính kèm giấy tờ và để lại SĐT (không bị ép nhập Email) ➔ Nhận ngay Mã phiếu hẹn và Checklist giấy tờ cần chuẩn bị. *(Ở các đợt mở rộng sau có thể bổ sung Công cụ tự tính Án phí `3.1` hoặc Trợ lý AI trực đêm `3.2` cùng đổ dữ liệu về phễu này).*
4. **Báo chuông `< 5 giây` & Gọi lại chốt khách trong `5 – 15 phút` (`Lawyer PWA` — Module 2.2 & 2.3):** Điện thoại Luật sư nổ thông báo tức thì (`0đ/tháng`), mở xem trước tóm tắt + ảnh hồ sơ + bài viết khách vừa đọc để gọi tư vấn trúng đích ngay trong `5 – 15 phút` đầu, cập nhật 4 trạng thái xử lý và thống kê chính xác bài viết nào mang về hợp đồng cho Giám đốc.
