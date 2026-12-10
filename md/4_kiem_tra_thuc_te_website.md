# Báo cáo Kiểm tra Kỹ thuật, SEO/GEO & Kiểm kê Nội dung Thực tế — `https://pandoralegal.com/`

> **Ngày kiểm tra trực tiếp:** `10/12/2026` (kiểm tra live DOM, HTTP Headers, Network Timing, `robots.txt`, `sitemap.xml` và toàn bộ danh mục trang con trên `https://pandoralegal.com/` để bổ sung đầy đủ các mục chuyên gia đánh dấu *"cần kiểm tra thêm"* trong `1_phan_tich_pandora.md`).

---

## 1. Nền tảng Công nghệ Hiện tại & Lỗi Hiệu năng / Server Nghiêm trọng

### 1.1. Nền tảng (Tech Stack) hiện hữu
- **Đơn vị thiết kế & CMS:** **Vicogroup CMS** (`x-powered-by: Vicogroup.vn`, CSP `frame-ancestors 'self' https://web.vicogroup.vn`).
- **Backend & Web Server:** **ASP.NET MVC 5.3** trên **.NET Framework 4.0** / **Microsoft-IIS/10.0** (sử dụng `ASP.NET_SessionId`, `__RequestVerificationToken`, endpoint đo màn hình `GET /Home/SetScreenWidth?width=...`).
- **Frontend Libraries:** jQuery, Bootstrap, Slick Carousel (`6` slider trên trang chủ), Font Awesome 6 Pro (`5` file `.woff2` local), font San Francisco Text (`5` file `.woff2` local) + Google Fonts Barlow.
- **Caching / CDN:** `cache-control: private` trên HTML gốc — không có CDN hay cơ chế Edge Caching.

### 1.2. Các lỗi kỹ thuật & nghẽn tốc độ phát hiện trực tiếp
1. **Lỗi `HTTP 500 Internal Server Error` ngầm trên MỌI trang:**
   - Trong `<head>` của tất cả các trang đều khai báo `<link rel="preload" href="/images/configs/2025/11/19/logo-256.png?w=300&format=webp" as="image" type="image/webp">`.
   - Trình xử lý ảnh của server ASP.NET bị crash với tham số `format=webp`, trả về mã lỗi **`HTTP 500`** trên mọi lượt tải trang.
2. **Nghẽn tải trang `25 – 50+ giây` do Session Lock + Thiếu Lazy-load + Quá nhiều Slider:**
   - Trang chủ tải **84–115+ HTTP requests**, chứa **61 ảnh gốc** (~90 thẻ `<img>` trên DOM sau khi **6 bộ Slick Carousel** nhân bản slide; riêng Hero Slider đầu trang có tới **16 slides**).
   - **95,1% ảnh trên trang chủ (58/61 ảnh) KHÔNG có `loading="lazy"`** (chỉ 3 ảnh ở footer/nút Zalo có lazy-load).
   - Trình duyệt gửi đồng loạt hơn 50 request resize ảnh động (`?w=300`, `?w=500`, `?w=1900`...) kèm cookie `ASP.NET_SessionId`, gây nghẽn hàng đợi IIS kéo dài 25–50 giây mới hoàn tất `window.onload`, thỉnh thoảng sinh lỗi `net::ERR_HTTP2_PROTOCOL_ERROR` khi chuyển trang.
3. **Điểm Lighthouse Desktop ghi nhận trực tiếp:**
   - **Accessibility:** `80 / 100` (thiếu `<main>`, 9 nút icon mạng xã hội/liên hệ nổi không có `aria-label`, iframe Google Maps thiếu `title`, độ tương phản chữ bản quyền thấp `2.94`, nút chấm slider quá nhỏ `7.7×7.7px`).
   - **SEO kỹ thuật cơ bản:** `83 / 100` (`robots.txt` bị lỗi kết nối HTTP/2 khi tải đồng thời).
   - **Agentic Browsing ( Khả năng AI Agent đọc/tương tác):** **`0 / 100`**.

---

## 2. Kết quả Kiểm tra Technical SEO & AI Search (GEO)

### 2.1. Dữ liệu có cấu trúc (`JSON-LD Schema`)
- **Số lượng `<script type="application/ld+json">` trên toàn website: `0` (Không có bất kỳ Schema nào)** trên tất cả các template (Trang chủ, Đội ngũ, Hồ sơ luật sư, Danh mục, Bài viết, Liên hệ).
- Thiếu toàn bộ: `LegalService`, `LocalBusiness`, `Organization`, `Attorney` / `Person`, `FAQPage`, `BreadcrumbList`, `Article`, `VideoObject`.
- **Hệ quả thực tế trên AI Search (GEO):** Google AI Overview hiện chưa phân biệt rõ thực thể, dẫn đến cảnh báo nhầm lẫn giữa **Công ty Luật TNHH Pandora** và **Hồ sơ Pandora (Pandora Papers)**.

### 2.2. Cấu trúc thẻ Heading (`<h1>` – `<h6>`)
- **Trang chủ (`/`), Đội ngũ (`/co-van-chuyen-gia/`), Hồ sơ luật sư, Kiến thức (`/kien-thuc-phap-luat/`), Liên hệ (`/lien-he/`):**
  - **`0` thẻ `<h1>`, `0` thẻ `<h2>`, `0` thẻ `<h3>`–`<h6>`!** Toàn bộ tiêu đề trang và tiêu đề khối (`GIỚI THIỆU VỀ PANDORA`, `CỐ VẤN - CHUYÊN GIA`...) đều dùng thẻ `<div>`.
- **Trang Danh mục & Chi tiết bài viết:**
  - Có `1` thẻ `<h1>` (tiêu đề in hoa), nhưng **`0` thẻ `<h2>`/`<h3>`** (các tiêu đề phụ trong bài viết chỉ là thẻ `<p>`/`<div>` in đậm).

### 2.3. Thẻ Meta, Open Graph & Lỗi biên tập nghiêm trọng
- **Trang chủ:** `<title>` và `<meta name="description">` đều chỉ có đúng 2 chữ `"Luật Pandora"`. Không có thẻ `twitter:*`.
- **Trang Đội ngũ (`/co-van-chuyen-gia/`):** Bị lỗi chính tả trực tiếp trên `<title>`, `<meta name="description">`, `og:title`, `og:description`, `og:site_name`: **`"Cố vấn chyên gia"`** (thiếu chữ `u`). Thẻ `<meta property="og:image" />` bị rỗng không có `content`, và toàn bộ **6 ảnh chân dung luật sư trên trang này đều rỗng `alt`**.
- **Lỗi dán nhầm URL vào `<title>`:** Bài `/uu-tien-cho-doanh-nghiep-cong-nghe-va-sang-tao-dau-tu-tai-cac-cum-cong-nghiep/` có thẻ `<title>` bị dán nguyên đường link `https://lsvn.vn/uu-tien-cho-doanh-nghiep-cong-nghe-va-sang-tao-dau-tu-tai-cac-cum-cong-nghiep-a179158.html`.

### 2.4. `robots.txt`, `sitemap.xml` & Canonical / Redirects
- **HTTPS & Canonical Host:** Đã chạy chuẩn trên `https://pandoralegal.com` (có HSTS; `https://www.pandoralegal.com/...` đã `301` chuẩn về non-`www`).
- **`robots.txt` (`200 OK`):**
  ```text
  user-agent: *
  allow: /
  disallow: /Scripts

  sitemap: https://pandoralegal.com/sitemap.xml
  ```
  *(Chưa chặn trang tìm kiếm nội bộ `/tim-kiem-tin-tuc/` và endpoint hệ thống `/Home/SetScreenWidth`).*
- **`sitemap.xml` (`200 OK` — nhưng là FILE TĨNH LỖI THỜI):**
  - Được tạo thủ công bằng công cụ miễn phí `www.xml-sitemaps.com` từ ngày `11/02/2026`, **CMS không tự sinh động**.
  - Tổng cộng 29 thẻ `<url>` (chỉ gồm 25 URL thực + **4 bài viết bị lặp 2 lần** có `/` và không có `/`).
  - Vẫn chứa URL nhân sự đã xóa (`/co-van-chuyen-gia/dinh-hai/`), trong khi **thiếu toàn bộ 9 bài viết mới và 2 nhân sự mới** đăng từ tháng 04–12/2026.
- **3 lỗi kỹ thuật Index / Redirect cần xử lý dứt điểm khi làm web mới:**
  1. **Duplicate Trailing Slash:** Truy cập bài viết không có `/` ở cuối vẫn trả `200 OK` thay vì `301` về bản chuẩn.
  2. **Lỗi Canonical Phân trang:** `/kien-thuc-phap-luat/?i=2` gắn `canonical` trỏ ngược về trang 1 (`/kien-thuc-phap-luat/`), khiến Google bỏ qua dữ liệu từ trang 2 trở đi.
  3. **Lỗi Soft-404 (`302` về Trang chủ):** Các URL đã xóa (`/co-van-chuyen-gia/dinh-hai/`) hoặc URL danh mục cha (`/tin-tuc-hoat-dong/`) đều trả `HTTP 302` đẩy về `/` thay vì `404`/`410` hoặc trang danh mục tổng.

---

## 3. Kiểm kê Thực tế Chức năng, Đội ngũ & Nội dung (Phục vụ Thiết kế mới & Redirect 301)

### 3.1. Khối Dịch vụ hiện tại: Hoàn toàn là ảnh PNG tĩnh không bấm được
- Trên trang chủ, phần `"Dịch vụ pháp lý chuyên biệt dành cho doanh nghiệp"`, `"Dịch vụ cá nhân"` và `"Từ chối thực hiện các dịch vụ"` thực chất là **4 tấm ảnh PNG (`?w=600`) nằm chung trong slider cột phải** cùng với ảnh `"Thông báo nghỉ lễ"`.
- **Không có thẻ `<a>` liên kết, bấm vào không có tác dụng**, và hoàn toàn không tồn tại bất kỳ trang dịch vụ nào trên toàn website.

### 3.2. Kiểm kê Đầy đủ Đội ngũ Nhân sự hiện có trên Website (`7` hồ sơ — đúng quy mô 5–10 người)

| STT | Họ tên & Chức danh thực tế | URL hiện tại trên website cũ | Hiện trạng dữ liệu trên trang chi tiết | Hướng xử lý & Redirect `301` đề xuất |
|:---:|---|---|---|---|
| 1 | **LS. Bùi Xuân Lai** — Giám đốc, Đoàn LS TP. Hà Nội (Nguyên Thẩm phán – Chánh tòa TAND tỉnh Nam Định, >30 năm kinh nghiệm) | `/luat-su-bui-xuan-lai-giam-doc-cong-ty-luat-pandora-doan-luat-su-thanh-pho-ha-noi-nguyen-tham-phan-chanh-toa-toa-an-nhan-dan-tinh-nam-dinh/` | Đang bị đăng nhầm thành **1 bài tin tức** trong danh mục ẩn `/tin-tuc-hoat-dong/gioi-thieu/` (có đầy đủ lĩnh vực, báo chí cộng tác: Báo Pháp luật, VietTimes, Lao Động, Tiền Phong, Tạp chí Tòa án, LSVN; Zalo `0902 160 777`). | Đưa lên vị trí dẫn đầu trang Đội ngũ (`/doi-ngu-luat-su/bui-xuan-lai`) và `301` từ URL bài viết cũ sang. |
| 2 | **LS. Trần Hoàng Mỹ Linh** — Luật sư (8 năm kinh nghiệm) | `/co-van-chuyen-gia/luat-su-tran-hoang-my-linh/` | Hồ sơ duy nhất trong `/co-van-chuyen-gia/` có nội dung giới thiệu (8 năm KN; Dân sự, Hình sự, Đất đai, Thừa kế, Hợp đồng, KD-TM, Lao động, HN&GĐ) và có nhiều bài bình luận trên LSVN. | Giữ/chuẩn hóa URL hồ sơ + liên kết tự động các bài viết/video do luật sư bình luận. |
| 3 | **LS. Vũ Tiến Đức** — Luật sư | `/co-van-chuyen-gia/vu-tien-duc/` | **Trống 0 chữ giới thiệu**, nhãn chức danh viết thường `"luật sư"`. | Bổ sung bio, thế mạnh chuyên môn, ảnh chân dung chuẩn. |
| 4 | **LS. Phí Thanh Long** — Luật sư | `/co-van-chuyen-gia/phi-thanh-long-vs-bui-xuan-lai/` | Tiêu đề & URL bị ghi `"Phí Thanh Long vs Bùi Xuân Lai"` (dùng ảnh chụp đôi với Giám đốc), **trống 0 chữ giới thiệu**. | Tách hồ sơ cá nhân độc lập + `301` từ URL `*-vs-bui-xuan-lai/` sang URL mới. |
| 5 | **LS. Ngô Thanh Quảng** — Luật sư | `/co-van-chuyen-gia/ngo-thanh-quang-vs-bui-xuan-lai/` | Tiêu đề & URL bị ghi `"Ngô Thanh Quảng vs Bùi Xuân Lai"` (đang bị Google bốc thẳng lên Sitelinks trang tìm kiếm!), **trống 0 chữ giới thiệu**. | Tách hồ sơ cá nhân độc lập + `301` khẩn cấp từ URL cũ để xóa Sitelink xấu trên Google. |
| 6 | **LS. Đào Xuân Tiến** — Luật sư | `/co-van-chuyen-gia/dao-xuan-tien-vs-bui-xuan-lai/` | Tiêu đề & URL bị ghi `"Đào Xuân Tiến vs Bùi Xuân Lai"`, **trống 0 chữ giới thiệu**. | Tách hồ sơ cá nhân độc lập + `301` từ URL cũ sang URL mới. |
| 7 | **Dương Thị Diễm Quỳnh** — Trợ lý Luật sư / Chuyên viên pháp lý | `/co-van-chuyen-gia/chuyen-vien-phap-ly-duong-thi-diem-quynh/` | Tên hiển thị dư khoảng trắng đầu dòng, **trống 0 chữ giới thiệu**. | Chuẩn hóa hồ sơ nhân sự hỗ trợ hoặc nhóm Chuyên viên pháp lý + `301`. |
| *(Đã xóa)* | *(Hồ sơ cũ `dinh-hai` còn sót trong `sitemap.xml`)* | `/co-van-chuyen-gia/dinh-hai/` | Đang trả `HTTP 302` đẩy về `/`. | Trả `410 Gone` hoặc `301` về trang danh sách Đội ngũ luật sư. |

### 3.3. Kiểm kê Danh mục & Toàn bộ Bài viết / Video hiện có (`21` bài viết + `13` thẻ link YouTube)
Quy mô dữ liệu hiện tại rất gọn, có thể rà soát và di chuyển/chuyển hướng `301` trọn vẹn 100%:
- **Danh mục Tin tức (`/tin-tuc-hoat-dong/{category}/`):**
  1. `Luật & Chính sách` (`/tin-tuc-hoat-dong/luat-chinh-sach/`): **9 bài** (đa số dẫn lại từ `LSVN`, `Chinhphu.vn`; các bài mới tháng 09–12/2026 gồm 1 đoạn dẫn LSVN trích lời LS. Trần Hoàng Mỹ Linh kèm nhúng 1 video YouTube từ kênh `DIỄN ĐÀN DÂN SINH`, chưa có transcript).
  2. `Đất đai & Tài sản` (`/tin-tuc-hoat-dong/dat-dai-tai-san/`): **8 bài** (dẫn từ `LSVN`; có 1 bài bị **lệch hẳn URL và nội dung**: URL là `/hoi-thao-dao-tao-nganh-luat-cac-truong-dai-hoc-ngoai-cong-lap-o-viet-nam/` nhưng nội dung thực tế là *"Vụ án hủy hoại rừng ở Krông Pa..."*).
  3. `Doanh nghiệp & Thương mại` (`/tin-tuc-hoat-dong/doanh-nghiep-thuong-mai/`): **0 bài (Trống)**.
  4. `Giáo dục & Hội thảo` (`/tin-tuc-hoat-dong/giao-duc-hoi-thao/`): **0 bài (Trống)**.
  5. Danh mục ẩn `giới thiệu` (`/tin-tuc-hoat-dong/gioi-thieu/`): **4 bài** (1 bài hồ sơ LS. Bùi Xuân Lai + 3 bài thông báo nghỉ lễ, trong đó 2 bài nghỉ lễ 30/4 bị trùng nhau).
- **Đặc điểm cấu trúc URL bài viết cần lưu ý đặc biệt khi làm Redirect 301:**
  - Tất cả 21 bài viết hiện nằm trực tiếp ở **cấp gốc `/{article-slug}/`** (không có tiền tố `/tin-tuc/`).
  - Có **4 bài bị lỗi dán thẳng URL ngoài làm slug**:
    - `/https-lsvn-vn-khong-de-thu-tuc-giam-doc-tham-bi-lam-dung-hoac-tro-thanh-cap-xet-xu-thu-ba-a183580-html/`
    - `/https-lsvn-vn-dat-de-danh-cho-con-chau-co-bi-tinh-thue-a183068-html/`
    - `/https-youtu-be-et8kko1ybi/`
    - `/https-youtube-com-shorts-vgrbtzybag4/`
- **Mục `Kiến thức pháp luật` (`/kien-thuc-phap-luat/`):**
  - Gồm **13 thẻ video** (12 thẻ ở trang 1, 1 thẻ ở `?i=2`), **không có trang bài viết con trên web** mà bấm vào nhảy thẳng sang YouTube bên ngoài (lẫn cả thông báo nghỉ lễ, bài hát *"Cánh diều vàng"* và playlist ngoài).

### 3.4. Kiểm tra Trang Liên hệ (`/lien-he/`) & Kênh Tiếp nhận Khách hàng
- **Form hiện có (5 trường):** `Họ tên (*)` · `Số điện thoại (*)` · `Email (*)` · `Công ty` · `Nội dung (*)` + nút `GỬI NGAY`.
- **Điểm nghẽn chuyển đổi thực tế:**
  - Bắt buộc nhập **`Email (*)`** gây cản trở khách hàng cá nhân (đất đai, thừa kế, hình sự) vốn chỉ muốn để lại Số điện thoại / Zalo để luật sư gọi lại nhanh.
  - Chưa có ô chọn **Lĩnh vực cần tư vấn** và **Mức độ khẩn / Nhu cầu** để sàng lọc hồ sơ trước cho luật sư.
  - Chưa có dòng **cam kết bảo mật thông tin ban đầu** dưới form.
  - Khung thông tin chính của trang Liên hệ lại **thiếu số Hotline và Giờ làm việc** (chỉ để Địa chỉ + Gmail `luatpandora@gmail.com`), trong khi cột phải trang Liên hệ lại bày 10 link Tin tức & YouTube gây phân tán sự chú ý.
- **Mạng xã hội & Liên hệ nổi:**
  - Nút gọi `0837 188 888` và Zalo `https://zalo.me/0837188888` hoạt động tốt (cần giữ phát huy).
  - Cả 3 icon Facebook (`http://facebook.com/`), TikTok (`https://www.tiktok.com/`), YouTube (`https://www.youtube.com/`) ở Header, Footer và cụm nút nổi góc phải đều trỏ về trang chủ MXH chung (trong khi kênh YouTube thực tế đang nhúng video trong bài là `https://www.youtube.com/channel/UCMU4X5wSo7larIlE6b_FeGA`).
