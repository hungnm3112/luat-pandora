# Tài Liệu Tổng Hợp Chiến Lược (Handoff): Nâng Cấp Website & Web App Chuyển Đổi Theo Mô Hình 9 Module — Công Ty Luật TNHH Pandora

> **Trạng thái tài liệu:** `ĐÃ ĐỒNG BỘ 1-1 VỚI BỘ BÁO CÁO GIÁM ĐỐC (FILE 6) & ĐẶC TẢ KỸ THUẬT DEV (FILE 7) — NGÀY 15/12/2026`
> **Hệ thống tài liệu dự án:**
> 1. **Khảo sát & Đo kiểm hiện trạng:** `1_phan_tich_pandora.md`, `2_giao_dien.md`, `3_noi_dung_trang_dich_vu_va_title_meta.md`, `4_kiem_tra_thuc_te_website.md`.
> 2. **Yêu cầu gốc & Handoff chiến lược:** `requirement.md` và `5_de_xuat_dot_pha_handoff.md` *(file này)*.
> 3. **Bộ tài liệu xuất bản chính thức:**
>    - Trình Giám đốc: `6_bao_cao_de_xuat_module_va_du_toan_luat_pandora.md` (`.docx`) + `6.Bảng tích chọn tính năng và dự toán chi phí - Luật Pandora.xlsx`.
>    - Làm việc với Đội Code / VICO Group: `7_dac_ta_ky_thuat_module_va_du_toan_danh_cho_dev.md` (`.docx`).

---

## 1. Tóm Tắt Điều Hành & Chuyển Dịch Tư Duy Triển Khai

### 1.1. Chẩn đoán thực tế trên `https://pandoralegal.com/`
- **Lợi thế thương hiệu sẵn có:** Công ty Luật TNHH Pandora quy tụ đội ngũ tinh gọn **~7 nhân sự chuyên môn**, dẫn dắt bởi Giám đốc **LS. Bùi Xuân Lai** (*Nguyên Thẩm phán, Chánh tòa TAND tỉnh Nam Định, >30 năm kinh nghiệm xét xử*) và nhiều bài bình luận chuyên môn trên *Tạp chí Luật sư Việt Nam (LSVN)*.
- **Điểm nghẽn kinh doanh & kỹ thuật đã kiểm chứng:**
  - Dù tốc độ hiển thị khung đầu trên Wi-Fi khá nhanh (`LCP ~1.58–1.92 giây`), website hiện chỉ vận hành như một **"trang đăng lại tin tức"** thay vì **"kênh thu hút và chuyển đổi khách hàng"**: hoàn toàn **không có trang Dịch vụ** (4 ô dịch vụ trên trang chủ chỉ là ảnh PNG tĩnh không bấm được), hồ sơ Giám đốc nằm nhầm ở danh mục ẩn, 3 luật sư bị đặt tiêu đề/URL lỗi `"A vs Bùi Xuân Lai"`, bấm xem video bị đẩy văng sang YouTube.
  - Dưới tầng kỹ thuật (`ASP.NET MVC 5.3 / .NET 4.0` cũ): **`0` dữ liệu cấu trúc `Schema JSON-LD`** (khiến Google AI Overview nhầm *Luật Pandora* với *Hồ sơ Pandora / Pandora Papers*), **`0` thẻ `H1–H6`** trên 4 trang đích chính, lỗi **`HTTP 500` ngầm** ở bộ nén ảnh `WebP` làm trang chủ tải ngầm `~7.3 MB` ảnh PNG với `Cache TTL = 0s`, và `sitemap.xml` tĩnh bỏ quên từ `11/02/2026`.

### 1.2. Nguyên tắc chiến lược đã chốt (Tránh đầu tư dàn trải, tập trung chốt khách nhanh)
1. **Khóa phạm vi `Web-only` (Chỉ Website & Web App):** Tập trung giải quyết triệt để phễu tìm kiếm Google/AI ➔ Đặt lịch trên Web ➔ Báo chuông điện thoại Luật sư gọi lại trong **`5 – 15 phút`**. Không ôm việc tích hợp đa kênh Zalo OA/Fanpage 2 chiều hay chạy quảng cáo ở giai đoạn này để giữ chi phí gọn và rõ trách nhiệm nghiệm thu.
2. **Chia thành 9 Module độc lập theo Agile Sprint — Tích chọn tới đâu tính tiền tới đó:**
   - Thay vì đóng gói cứng bắt mua trọn bộ phần mềm lớn ngay từ đầu (hoặc dựng `AI Chatbot` khi website chưa có kho bài viết chuẩn khiến AI không có dữ liệu đọc), toàn bộ dự án tách thành **3 Nhóm (9 Module `1.1 -> 3.3`)**:
     - **Nhóm 1 (`1.1 – 1.3` | Cơ bản bắt buộc):** Xây mặt tiền uy tín, khung đăng bài chuẩn `SEO + GEO` và giữ 100% link cũ.
     - **Nhóm 2 (`2.1 – 2.3` | Cần thiết để chốt khách):** Web App đặt lịch 30 giây cho khách + Sổ tiếp nhận `PWA` báo chuông `0đ/tháng` trên điện thoại Luật sư + Bảng thống kê bài viết ra khách.
     - **Nhóm 3 (`3.1 – 3.3` | Mở rộng lắp thêm sau):** Công cụ tự tính Án phí/Thừa kế, Trợ lý AI trực đêm 24/7 khóa nguồn tài liệu và Cổng tra cứu tiến độ hồ sơ + Danh thiếp số `vCard/QR/NFC`.
3. **Không lệ thuộc phí thuê bao CRM hàng tháng:** Sử dụng kiến trúc **Sổ tiếp nhận nội bộ chuẩn `Web App PWA` (4 trạng thái) + thông báo đẩy `Web Push / Telegram Bot / Email` miễn phí `0đ/tháng`** phù hợp đúng quy mô ~7 nhân sự.

---

## 2. Sơ Đồ Kiến Trúc Phễu Chuyển Đổi & Lộ Trình Cuốn Chiếu 3 Nhóm Module

```mermaid
flowchart LR
    subgraph N1["NHÓM 1: CƠ BẢN BẮT BUỘC (14 Ngày công | 13 Triệu)"]
        M11["1.1 (7 ngày | 6,5tr)<br/>Trang chủ, 5-6 Trang Dịch vụ,<br/>7 Hồ sơ LS, Adaptive Mobile/PC"]
        M12["1.2 (4 ngày | 4tr)<br/>CMS đăng bài chuẩn GEO,<br/>Video tại web, Nén WebP < 1.2MB"]
        M13["1.3 (3 ngày | 2,5tr)<br/>Schema JSON-LD, /llms.txt,<br/>Sitemap động & 301 (28 URL cũ)"]
    end

    subgraph N2["NHÓM 2: CẦN THIẾT CHỐT KHÁCH (12 Ngày công | 12 Triệu)"]
        M21["2.1 (4 ngày | 4tr)<br/>Web App Đặt lịch 30 giây,<br/>Đính ảnh hồ sơ, Không ép Email"]
        M22["2.2 (6 ngày | 6tr)<br/>Sổ tiếp nhận PWA trên ĐT Luật sư<br/>Báo chuông < 5s (0đ/tháng)"]
        M23["2.3 (2 ngày | 2tr)<br/>Thống kê Bài viết/Lĩnh vực<br/>ra khách & Đồng bộ GA4"]
    end

    subgraph N3["NHÓM 3: TIỆN ÍCH MỞ RỘNG LẮP SAU (16 Ngày công | 17 Triệu)"]
        M31["3.1 (4 ngày | 4tr)<br/>Tự tính Án phí NQ326,<br/>Thừa kế BLDS, Phí Sổ đỏ & Check 60s"]
        M32["3.2 (8 ngày | 8,5tr)<br/>Trợ lý AI trực đêm 24/7<br/>(Closed-Domain RAG khóa nguồn)"]
        M33["3.3 (4 ngày | 4,5tr)<br/>Cổng tra cứu tiến độ OTP<br/>& Danh thiếp số vCard/QR/NFC"]
    end

    N1 -->|"Go-live Web mới, đón khách Google/AI"| N2
    N2 -->|"Số liệu thực tế chỉ ra mảng cần mở rộng"| N3
```

---

## 3. Chi Tiết Giá Trị Kinh Doanh, Ranh Giới Phạm Vi & Định Giá Tham Chiếu 9 Module

> **Cơ sở định giá thực tế thị trường 2026:** Tính theo năng suất ứng dụng công cụ AI hỗ trợ lập trình kết hợp tận dụng Core CMS sẵn có của nhà thầu web SME (`~0,95 – 1,1 triệu VNĐ / ngày công`; cột `Số ngày công dự kiến` là mốc tham chiếu duy nhất đã tính gộp biên độ dự phòng chỉnh sửa giao diện, tích hợp và kiểm thử).

### 3.1. Nhóm 1 — Cơ bản bắt buộc (`14 ngày công` | `13 triệu VNĐ`)
- **`Module 1.1` — Trang chủ mới, 5–6 Trang Dịch vụ & Hồ sơ 7 Luật sư (`7 ngày công` | `6,5 triệu VNĐ`):**
  - Thiết kế `Adaptive UI/UX` tách bạch hành vi: **Mobile** gom gọn thành 1 thanh đáy `Sticky Bottom Bar` (`Gọi` | `Zalo` | `Đặt lịch nhanh`); **PC** có mục lục neo `Sticky TOC`, mã quét `QR Zalo` và **nút tải `PDF Hồ sơ năng lực công ty`** cho khách Doanh nghiệp trình sếp.
  - Dựng chuẩn thẻ `H1–H3` cho Trang chủ 9 khối, Giới thiệu, Liên hệ, 5–6 Landing Page Dịch vụ 8 khối (kèm *Tình huống thực chiến ẩn danh* & *Nguyên tắc tính phí minh bạch*), 7 Hồ sơ Luật sư (đưa Giám đốc LS. Bùi Xuân Lai lên đầu, xóa sạch tiêu đề lỗi `*-vs-bui-xuan-lai`) và thanh thông báo nghỉ lễ tự ẩn (`expired_at`).
- **`Module 1.2` — Trang quản trị đăng bài theo mẫu chuẩn GEO, Khung Video tại web & Nén `WebP` (`4 ngày công` | `4 triệu VNĐ`):**
  - Biểu mẫu CMS tách sẵn ô: *Tóm tắt câu trả lời nhanh 30s ➔ Nhận định từ thực tiễn xét xử của Luật sư Pandora ➔ Nội dung chi tiết ➔ Câu hỏi thường gặp (`FAQ`) ➔ Luật sư phụ trách*.
  - Nhúng khung phát Video + chữ tóm tắt (`Transcript`) ngay trên trang web (giữ khách ở lại web, không bị đẩy văng sang YouTube); tự động nén ảnh `WebP/AVIF` + bật `Cache-Control` đưa dung lượng trang chủ xuống `< 1.2 MB` (tải lại từ cache `< 100 KB`), xóa sạch lỗi `HTTP 500` và chặn lỗi dán nhầm URL vào tiêu đề.
- **`Module 1.3` — Nhận diện thương hiệu tự động trên Google/AI & Giữ 100% link bài cũ (`3 ngày công` | `2,5 triệu VNĐ`):**
  - Tự động sinh đồ thị `Schema JSON-LD` (`LegalService`, `LocalBusiness`, `Attorney`, `FAQPage`, `Article`, `BreadcrumbList`) chấm dứt lỗi Google AI nhầm với *Pandora Papers*; tự xuất `/llms.txt` cho AI Bot, `/sitemap.xml` động và bảng `301 Redirect` cho toàn bộ **28 URL bài viết & nhân sự cũ**.

### 3.2. Nhóm 2 — Cần thiết để đón & chốt khách nhanh (`12 ngày công` | `12 triệu VNĐ`)
- **`Module 2.1` — Công cụ chọn vấn đề, gửi ảnh giấy tờ & Đặt lịch 30 giây (`4 ngày công` | `4 triệu VNĐ`):**
  - `Web App Stepper` 3 bước mở ngay không tải lại trang: Chọn lĩnh vực ➔ Chọn mức độ gấp (ưu tiên ca Hình sự / Giấy triệu tập) & đính kèm ảnh chụp/`PDF` giấy tờ từ điện thoại ➔ Chọn kênh tư vấn, khung giờ & nhập SĐT (**không ép nhập Email**), chống spam `Turnstile`, trả ngay Mã phiếu hẹn và Checklist hồ sơ cần chuẩn bị.
- **`Module 2.2` — Sổ tiếp nhận khách trên điện thoại Luật sư (`PWA`) & Báo chuông `0đ/tháng` (`6 ngày công` | `6 triệu VNĐ`):**
  - Cài biểu tượng `Web App PWA` trực tiếp ra màn hình chính iOS/Android & PC cho tối đa 10 thành viên; bắn chuông báo tức thì (`< 5 giây`) miễn phí `0đ/tháng` qua `Web Push / Telegram Bot / Email` để Luật sư gọi lại chốt khách ngay trong **`5 – 15 phút` đầu**; bấm Gọi/Zalo 1 chạm, quản lý gọn 4 trạng thái (`Mới` ➔ `Đang tư vấn` ➔ `Đã ký HĐ` / `Từ chối`) và xuất danh sách ra `Excel/CSV`.
- **`Module 2.3` — Bảng thống kê bài viết & lĩnh vực mang lại nhiều khách nhất (`2 ngày công` | `2 triệu VNĐ`):**
  - Tự động lưu đường dẫn bài viết/trang dịch vụ gốc (`source_url`) của mọi lượt bấm Gọi, bấm Zalo và gửi phiếu đặt lịch; đồng bộ sự kiện sang `Google Analytics 4 (GA4)` & `Search Console` và hiển thị bảng tổng hợp dễ nhìn cho Giám đốc.

### 3.3. Nhóm 3 — Tiện ích mở rộng lắp thêm ở các đợt sau (`16 ngày công` | `17 triệu VNĐ`)
- **`Module 3.1` — Tiện ích khách tự tính Án phí (`NQ 326`), Thừa kế (`BLDS 2015`), Phí sổ đỏ & Tự kiểm tra hồ sơ 60s (`4 ngày công` | `4 triệu VNĐ`):** Chạy công thức pháp luật cố định trên trình duyệt (`0` phút vận hành/tuần), có nút đẩy kết quả thẳng sang `Module 2.1` và nút chia sẻ vào nhóm Zalo gia đình.
- **`Module 3.2` — Trợ lý AI trực đêm 24/7 khóa nguồn tài liệu (`Closed-Domain RAG` — `8 ngày công` | `8,5 triệu VNĐ`):** Chỉ lắp thêm sau khi kho bài viết ở Nhóm 1 đã đủ dày; khóa cứng `System Prompt` chỉ trả lời trong phạm vi bài viết Luật sư Pandora đã duyệt (không bịa điều luật, không hứa thắng kiện), tự tóm tắt hội thoại tạo phiếu vào `Module 2.2`.
- **`Module 3.3` — Cổng khách xem tiến độ hồ sơ (`OTP`) & Danh thiếp thông minh Luật sư (`vCard/QR/NFC` — `4 ngày công` | `4,5 triệu VNĐ`):** Khách đã ký hợp đồng nhập `Mã vụ việc + OTP` xem tiến độ 5 bước đồng bộ từ `Module 2.2`; trang danh thiếp điện tử `.vcf` / `QR Code` / tương thích ghi thẻ `NFC` cho 7 Luật sư khi đi hội thảo.

---

## 4. Định Mức Công Sức Vận Hành Nội Bộ Sau Bàn Giao (Quy Mô ~7 Nhân Sự)

| Vai trò tại Luật Pandora | Thao tác thực tế hàng tuần | Thời gian tốn / tuần |
|---|---|:---:|
| **Trợ lý Luật sư** | Đưa 1 – 2 bài phân tích / video có sẵn của Luật sư lên biểu mẫu đăng bài chuẩn và phân công khi có phiếu đặt lịch mới. | **2 – 2,5 giờ / tuần** |
| **Các Luật sư chuyên môn** | Điện thoại báo chuông đúng mảng phụ trách ➔ Đọc tóm tắt trong **15 giây** để gọi lại tư vấn ngay trong `5 – 15 phút` đầu & bấm **1 chạm** cập nhật trạng thái ký hợp đồng. | **Chỉ xử lý khi có khách thật** *(tiết kiệm hàng giờ hỏi dò thủ tục ban đầu)* |
| **Giám đốc (LS. Bùi Xuân Lai)** | Mở điện thoại xem bảng thống kê số lượng khách liên hệ, tỷ lệ ký hợp đồng và nhóm bài viết hiệu quả nhất. | **10 – 15 phút / tuần** |

---

## 5. Nguyên Tắc Đàm Phán & Khóa Hợp Đồng Với Nhà Thầu Kỹ Thuật (VICO Group)

1. **Yêu cầu báo giá tách rời từng Module (`1.1` đến `3.3`):** Sử dụng trực tiếp Sheet 2 (`2. Bảng gửi VICO báo giá`) của file Excel — không chứa cột giá AI nội bộ — để yêu cầu VICO điền rõ **Số ngày công cam kết** và **Đơn giá riêng** cho từng hạng mục, tuyệt đối không nhận báo giá gộp 1 cục mù mờ.
2. **Tận dụng lợi thế khách hàng cũ nâng cấp Core CMS:** Đàm phán ưu đãi trên phần khung CMS VICO đã có sẵn ở Nhóm 1, đồng thời yêu cầu cam kết chạy trên Core thế hệ mới (xóa dứt điểm lỗi `HTTP 500` WebP của bản `.NET 4.0` cũ).
3. **Nghiệm thu cuốn chiếu theo tiêu chí `Chốt hoàn thành (DoD)`:** Ban Giám đốc tích chọn `[✓]` các mục nào trên file Excel thì ký hợp đồng, kiểm thử và thanh toán đúng theo danh sách tiêu chí nghiệm thu của các mục đó (trình bày chi tiết trong file `6` và file `7`).
4. **Cam kết chủ quyền dữ liệu & Chi phí duy trì minh bạch:** Toàn bộ bài viết chuyên môn và danh sách khách hàng thuộc sở hữu độc quyền của Công ty Luật TNHH Pandora (có nút xuất ra `Excel/CSV` bất cứ lúc nào); tách bạch rõ phí duy trì Hosting + Tên miền hàng năm (`~3 – 6 triệu/năm`) và giữ phí phần mềm tiếp nhận/báo chuông ở mức **`0đ/tháng`**.
