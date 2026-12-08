from pathlib import Path
import subprocess
from docx import Document
from docx.shared import Cm, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from PIL import Image

ROOT = Path(__file__).resolve().parent
IMAGES = ROOT / "screenshots"
COMMIT = "c1b045dbdf105457362bb9b264921b5ed3a869d9"
REPO = "https://github.com/loegaire/it4409-rbac-202416617"
API = "https://it4409-rbac-202416617-api.vercel.app/api/v1"
FRONTEND = "https://loegaire.github.io/it4409-rbac-202416617/"


class Report:
    def __init__(self):
        self.doc = Document()
        self.md = []
        section = self.doc.sections[0]
        section.page_width = Cm(21)
        section.page_height = Cm(29.7)
        section.top_margin = Cm(1.6)
        section.bottom_margin = Cm(1.5)
        section.left_margin = Cm(1.7)
        section.right_margin = Cm(1.7)
        normal = self.doc.styles["Normal"]
        normal.font.name = "DejaVu Sans"
        normal.font.size = Pt(9.5)
        normal.paragraph_format.space_after = Pt(5)
        for name, size, color in [("Title", 20, "0F172A"), ("Heading 1", 15, "1D4ED8"), ("Heading 2", 12, "0F172A"), ("Heading 3", 10.5, "1D4ED8")]:
            style = self.doc.styles[name]
            style.font.name = "DejaVu Sans"
            style.font.size = Pt(size)
            style.font.color.rgb = RGBColor.from_string(color)
        footer = section.footer.paragraphs[0]
        footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
        footer.add_run("202416617 — Tô Quang Thịnh | Trang ")
        field = OxmlElement("w:fldSimple")
        field.set(qn("w:instr"), "PAGE")
        footer._p.append(field)

    def h(self, text, level=1):
        self.doc.add_heading(text, level)
        self.md.append(f"\n{'#' * level} {text}\n")

    def p(self, text="", bold=False):
        paragraph = self.doc.add_paragraph()
        run = paragraph.add_run(str(text))
        run.bold = bold
        self.md.append(str(text) + "\n")

    def table(self, headers, rows):
        table = self.doc.add_table(rows=1, cols=len(headers))
        table.style = "Table Grid"
        for i, value in enumerate(headers):
            table.rows[0].cells[i].text = str(value)
            for run in table.rows[0].cells[i].paragraphs[0].runs:
                run.bold = True
        for row in rows:
            cells = table.add_row().cells
            for i, value in enumerate(row):
                cells[i].text = str(value)
        self.doc.add_paragraph()
        self.md.append("| " + " | ".join(map(str, headers)) + " |")
        self.md.append("|" + "|".join(["---"] * len(headers)) + "|")
        for row in rows:
            self.md.append("| " + " | ".join(str(v).replace("\n", "<br>") for v in row) + " |")
        self.md.append("")

    def figure(self, number, caption, description):
        path = IMAGES / f"{number}.png"
        if not path.exists():
            raise FileNotFoundError(path)
        with Image.open(path) as image:
            width_px, height_px = image.size
        width = 16.5
        height = width * height_px / width_px
        if height > 19.5:
            height = 19.5
            width = height * width_px / height_px
        self.doc.add_picture(str(path), width=Cm(width))
        self.doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
        self.p(caption, bold=True)
        self.p(description)
        self.md.append(f"![{caption}](screenshots/{number}.png)\n")

    def page(self):
        self.doc.add_page_break()

    def save(self):
        (ROOT / "content.md").write_text("\n".join(self.md), encoding="utf-8")
        target = ROOT / "202416617_ToQuangThinh_Ex4_RBAC.docx"
        self.doc.save(target)
        subprocess.run(["libreoffice", "--headless", "--convert-to", "pdf", "--outdir", str(ROOT), str(target)], check=True)


r = Report()
# Title and submission information
r.p("ĐẠI HỌC BÁCH KHOA HÀ NỘI", bold=True)
r.p("TRƯỜNG CÔNG NGHỆ THÔNG TIN VÀ TRUYỀN THÔNG", bold=True)
r.h("BÁO CÁO CÁ NHÂN", 1)
r.h("BÀI TẬP FULLSTACK – QUẢN LÝ NGƯỜI DÙNG VÀ PHÂN QUYỀN RBAC", 2)
r.p("Học phần: Công nghệ Web và Dịch vụ trực tuyến (IT4409)")
r.table(["Thông tin", "Nội dung"], [
    ["Họ và tên", "Tô Quang Thịnh"],
    ["MSSV", "202416617"],
    ["Lớp / Mã lớp học", "IT4409 / 2026.1"],
    ["Email sinh viên", "202416617@sis.hust.edu.vn"],
    ["Nhóm BTL", "Bài tập cá nhân (không có nhóm)"],
    ["Giảng viên", "Giảng viên phụ trách IT4409"],
    ["Ngày nộp", "08/12/2026"],
])
r.h("MỤC LỤC", 1)
for item in ["1. Thông tin nộp bài", "2. Tổng quan kết quả", "3. Quá trình phát triển", "4. Kiến trúc và thiết kế đã hiện thực", "5. Triển khai online", "6. Minh họa kết quả", "7. Kiểm thử", "8. Phân tích và giải thích", "9. Khai báo sử dụng AI", "10. Tự đánh giá và bài học"]:
    r.p(item)
r.page()

r.h("1. Thông tin nộp bài")
r.h("1.1. Đường dẫn", 2)
r.table(["Hạng mục", "Đường dẫn", "Ghi chú"], [
    ["Repository mã nguồn", REPO, "Public"],
    ["Commit được chấm", COMMIT, "Commit code và hướng dẫn triển khai"],
    ["Frontend online", FRONTEND, "GitHub Pages"],
    ["Backend – Base URL", API, "Vercel production"],
    ["Postman collection", REPO + "/blob/" + COMMIT + "/postman/IT4409-RBAC.postman_collection.json", "T01–T24"],
    ["Video demo", "Không có", "Không bắt buộc"],
])
r.h("1.2. Tài khoản để giảng viên kiểm tra trên bản online", 2)
r.table(["Vai trò", "Email", "Mật khẩu"], [
    ["super-admin", "gv.admin@rbac.local", "Lecturer@2026"],
    ["user-manager", "gv.manager@rbac.local", "Lecturer@2026"],
    ["auditor", "gv.auditor@rbac.local", "Lecturer@2026"],
    ["member", "gv.member@rbac.local", "Lecturer@2026"],
])
r.p("Tài khoản sinh viên: 202416617@sis.hust.edu.vn / Admin@2026. Đây đều là tài khoản demo, không phải mật khẩu cá nhân.")
r.h("1.3. Môi trường", 2)
r.table(["Thành phần", "Phiên bản / Dịch vụ"], [
    ["Node.js (máy phát triển)", "v24.23.0"],
    ["Express / Mongoose", "express 5.2.1 / mongoose 8.20.1"],
    ["CSDL", "MongoDB Atlas M0, AWS Singapore, database it4409_rbac"],
    ["Nơi chạy Backend", "Vercel Hobby – serverless function"],
    ["Nơi chạy Frontend", "GitHub Pages – React 18 CDN, Babel 7.28.4, Axios"],
])

r.h("2. Tổng quan kết quả")
r.h("2.1. Bảng hoàn thành chức năng", 2)
features = [
    "Đăng nhập POST /auth/tokens, GET /me",
    "Middleware authenticate, requirePermission ở mọi endpoint",
    "GET /users: tìm kiếm, lọc trạng thái/vai trò, sắp xếp, phân trang",
    "POST /users: allow-list, mật khẩu mạnh, vai trò mặc định, chống leo thang",
    "PATCH /users/:userId: cập nhật một phần, khóa/mở khóa, BR-03/BR-04",
    "DELETE /users/:userId: xóa mềm",
    "Gán / gỡ vai trò idempotent, chống leo thang",
    "CRUD vai trò, thay bộ quyền, BR-05/BR-06",
    "GET /permissions, GET /roles/:roleId/permissions",
    "Định dạng lỗi thống nhất, đúng mã trạng thái",
    "Frontend: đăng nhập, Axios interceptor, xử lý 401 tập trung",
    "Frontend: hiển thị theo quyền",
    "Frontend: Người dùng, modal Thêm/Sửa/Gán vai trò",
    "Frontend: Vai trò, modal Vai trò",
    "Responsive dưới 768px",
    "Triển khai online Frontend + Backend + CSDL",
    "Phần mở rộng: triển khai online, Newman và serverless connection cache",
]
r.table(["#", "Chức năng", "Trạng thái", "Ghi chú"], [[i + 1, name, "Hoàn thành", "Đã kiểm chứng"] for i, name in enumerate(features)])
r.h("2.2. Tóm tắt (5–8 câu)", 2)
r.p("Sản phẩm là một IAM Portal fullstack quản lý người dùng, vai trò và danh mục quyền cố định. Backend dùng JWT chỉ chứa sub và luôn tra quyền từ MongoDB ở mỗi request nên thu hồi có hiệu lực ngay. Frontend có đủ màn hình theo quyền, validation, modal và responsive. Phần tự tin nhất là ma trận RBAC, chống leo thang và các quy tắc bảo vệ super-admin cuối cùng. Toàn bộ 68 test tích hợp và 56 assertion Newman trên production đều đạt. Giới hạn chính là chưa có refresh token, nhật ký kiểm toán và phân trang cursor cho dữ liệu rất lớn. Bản free hosting có thể khởi động chậm ở request đầu tiên sau thời gian nhàn rỗi.")

r.h("3. Quá trình phát triển")
r.h("3.1. Nhật ký thực hiện", 2)
r.table(["Ngày", "Công việc", "Thời gian (giờ)", "Commit", "Khó khăn gặp phải"], [
    ["06/12", "Khởi tạo, models, HTTP/RBAC utils", "2.0", "8cac9b1", "Chuẩn hóa DTO và allow-list"],
    ["06/12", "JWT authentication và /me", "1.5", "f3bc699", "Chỉ đưa sub vào JWT"],
    ["06/12", "Users và gán/gỡ vai trò", "2.0", "92ecfa2", "BR-02/03/04 và idempotent"],
    ["06/12", "Roles, permissions, seed", "1.5", "ae67762", "Quyền thay đổi phải kiểm tra cả thêm và bớt"],
    ["06/12", "Frontend React/Axios", "3.0", "4a1bb1a", "Đồng bộ UI theo quyền và lỗi từng trường"],
    ["06/12", "68 test tích hợp và Postman", "2.0", "175ab9e", "Cô lập MongoDB test, fixture độc lập"],
    ["07/12", "Vercel, Pages, Atlas", "2.0", "f677540 / 7d8e6d4", "Sửa default export serverless"],
    ["07/12", "Kiểm thử online, sửa collection", "1.5", "dad323b", "Header helper và status/code"],
    ["07–08/12", "Bằng chứng S00–S19, báo cáo", "2.0", "c1b045d", "Babel runtime và thí nghiệm S18"],
    ["", "Tổng thời gian", "17.0", "", "Theo nhật ký công việc"],
])
r.h("3.2. Lịch sử commit", 2)
r.p("Kết quả git log --oneline --date=short --pretty=format:")
r.p("c1b045d docs: add deployment and verification guide\ndad323b test: make Postman fixtures deterministic online\n7d8e6d4 fix: export Express handler for Vercel runtime\nb12a4f3 fix: place student first in seeded user list\n33ca7c0 fix: pin Babel runtime for browser JSX\nf677540 feat: configure Vercel and GitHub Pages deployment\n071b8bb test: add Postman collection for T01-T24\n175ab9e test: cover RBAC rules and API edge cases\n90bf636 feat: wire Express server and deterministic seed\nae67762 feat: implement role and permission administration\n92ecfa2 feat: implement user management and role assignment\nf3bc699 feat: implement JWT authentication and profile\n8cac9b1 feat: add RBAC data models and API utilities\n4a1bb1a feat: build permission-aware React frontend\n52b6829 chore: initialize RBAC assignment workspace")
r.h("3.3. Cấu trúc thư mục thực tế", 2)
r.p(".github/workflows/pages.yml\nbackend/middleware/auth.js\nbackend/models/{Permission,Role,User}.js\nbackend/routes/{auth,users,roles,permissions}.js\nbackend/test/{auth,roles,users}.test.js, helpers.js\nbackend/utils/{http,rbac}.js\nbackend/{server,seed}.js, vercel.json, .env.example\nfrontend/index.html, README.md\npostman/IT4409-RBAC.postman_collection.json\nreport/build_report.py, content.md, screenshots/S00.png…S19.png\npackage.json, README.md")

r.h("4. Kiến trúc và thiết kế đã hiện thực")
r.h("4.1. Sơ đồ triển khai", 2)
r.figure("S00", "Hình S00. Sơ đồ triển khai với tên miền thật.", "Frontend GitHub Pages gọi API Vercel bằng HTTPS; request có Authorization/JSON không đơn giản phải qua OPTIONS preflight. Backend dùng Mongoose kết nối Atlas M0 tại Singapore.")
r.h("4.2. Khác biệt so với đề bài", 2)
r.table(["#", "Đặc tả trong đề", "Đã làm", "Lý do"], [
    ["1", "Mật khẩu database mẫu bằng MSSV", "Username 202416617, mật khẩu ngẫu nhiên mạnh; chỉ readWrite@it4409_rbac", "Không đặt credential yếu khi Network Access mở cho Vercel"],
    ["2", "Babel standalone không ghim phiên bản", "Ghim Babel 7.28.4", "Tránh automatic runtime tạo import trong script thường"],
    ["3", "Export { app } cho test", "Default export function và giữ thuộc tính .app", "Tương thích Vercel và test hiện có"],
    ["4", "Phần mở rộng refresh token/ETag", "Chưa hiện thực", "Tập trung đủ phạm vi bắt buộc và triển khai online"],
])
r.h("4.3. Bản đồ endpoint → mã nguồn", 2)
def permalink(path, lines):
    return f"{REPO}/blob/{COMMIT}/{path}#L{lines.replace('-', '-L')}"
endpoint_rows = [
    ["POST /auth/tokens", "backend/routes/auth.js:11–37", "công khai"],
    ["GET /me", "backend/routes/auth.js:39–43", "đã đăng nhập"],
    ["GET /users", "backend/routes/users.js:46–72", "users:read"],
    ["POST /users", "backend/routes/users.js:74–123", "users:create (+ roles:assign khi chọn role)"],
    ["PATCH /users/:userId", "backend/routes/users.js:130–162", "users:update"],
    ["DELETE /users/:userId", "backend/routes/users.js:164–174", "users:delete"],
    ["PUT /users/:userId/roles/:roleId", "backend/routes/users.js:182–189", "roles:assign"],
    ["DELETE /users/:userId/roles/:roleId", "backend/routes/users.js:191–202", "roles:assign"],
    ["POST /roles", "backend/routes/roles.js:67–94", "roles:create"],
    ["PUT /roles/:roleId/permissions", "backend/routes/roles.js:130–150", "roles:update"],
    ["DELETE /roles/:roleId", "backend/routes/roles.js:114–121", "roles:delete"],
]
r.table(["Endpoint", "Vị trí trong mã nguồn", "Permission kiểm tra"], endpoint_rows)
r.p("Permalink mẫu: middleware xác thực tại " + permalink("backend/middleware/auth.js", "6-31") + "; tiện ích RBAC tại " + permalink("backend/utils/rbac.js", "1-20") + ".")

r.h("5. Triển khai online")
r.h("5.1. Lựa chọn nền tảng", 2)
r.p("GitHub Pages phục vụ frontend tĩnh, Vercel chạy Express dưới dạng serverless và Atlas M0 lưu dữ liệu. Ba nền tảng có gói free, hỗ trợ HTTPS và không cần quản trị VM. Vercel có thể cold start và có giới hạn invocation; Atlas M0 giới hạn 512 MB; Pages chỉ phục vụ nội dung tĩnh. Tôi cache promise kết nối MongoDB qua backend/server.js:26–46 để giảm số lần mở kết nối và chấp nhận độ trễ cold start của gói free.")
r.h("5.2. Biến môi trường trên host", 2)
r.table(["Tên biến", "Mục đích", "Local khác host thế nào?"], [
    ["MONGODB_URI", "Kết nối database", "Local dùng MongoDB 127.0.0.1:27018; host dùng Atlas URI bí mật"],
    ["JWT_SECRET", "Ký và kiểm tra JWT", "Giá trị ngẫu nhiên riêng, lưu .env và Vercel Secret"],
    ["CORS_ORIGINS", "Origin được phép", "Host có https://loegaire.github.io; local có 127.0.0.1:5500 và localhost:5500"],
    ["ACCESS_TOKEN_TTL", "Thời hạn access token", "3600 giây ở cả hai"],
    ["RBAC_API_BASE", "URL API ghi vào artifact Pages", "Repository variable, không phải secret"],
])
r.h("5.3. Các bước triển khai", 2)
r.p("1) Tạo Atlas M0 AWS Singapore và user 202416617 chỉ có readWrite@it4409_rbac. 2) Thêm Network Access 0.0.0.0/0 cho IP động của Vercel. 3) Chạy npm run seed với MONGODB_URI trỏ Atlas, xác nhận 10 quyền, 5 role, 10 user. 4) Tạo Vercel project từ backend/, cấu hình bốn biến môi trường production và deploy backend/server.js bằng @vercel/node. 5) Đặt repository variable RBAC_API_BASE rồi chạy workflow Pages; workflow chỉ thay API base trong dist, không sửa component. 6) Đăng nhập bốn vai trò, kiểm tra CORS và chạy Newman production.")
r.figure("S01", "Hình S01. Vercel Production Deployment: Ready, main, commit fix: export Express handler for Vercel runtime.", "Deployment có domain production và trạng thái Ready; bản sửa serverless là commit 7d8e6d4.")
r.figure("S02", "Hình S02. Atlas Network Access và collection users.", "Rule 0.0.0.0/0 đang Active. Collection users có 10 documents, passwordHash bcrypt đã được che và roles là mảng ObjectId.")
r.h("5.4. Sự cố khi triển khai", 2)
r.table(["Hạng mục", "Nội dung"], [
    ["Triệu chứng", "FUNCTION_INVOCATION_FAILED; log: Invalid export found in module /var/task/server.js. The default export must be a function or server."],
    ["Cách tìm nguyên nhân", "Đọc Vercel function logs của request /api/v1/users và /auth/tokens"],
    ["Nguyên nhân gốc", "module.exports = { app } là object; @vercel/node yêu cầu default export là function/server"],
    ["Cách sửa", "Commit 7d8e6d48bf4401ffc85bd837c16b572cabc28771: module.exports = app; module.exports.app = app; deploy lại và kiểm tra 200/CORS"],
])
r.h("5.5. Số liệu đo trên bản online", 2)
r.table(["Phép đo", "Kết quả", "Thời điểm đo"], [
    ["Request cold start đầu tiên của collection", "4.2 giây", "07/12/2026, lần chạy Newman đầu"],
    ["POST /auth/tokens (server đang chạy)", "912 ms, 228 B", "08/12/2026"],
    ["GET /users?page=1&limit=10", "2.461 giây, 3.55 KB", "08/12/2026"],
    ["GET /users?page=1&limit=100", "1.390 giây, 3.55 KB", "08/12/2026"],
    ["OPTIONS khi mở Users rồi khóa 1 user", "3 request: GET users, GET roles, PATCH user", "Kiểm tra trên production"],
])
r.p("Hai phép đo limit có cùng kích thước vì database chỉ có 10 user nên limit=100 không trả thêm bản ghi; thời gian phụ thuộc mạng và serverless nên không dùng một lần đo để kết luận limit lớn nhanh hơn. Newman đo trung bình 1084 ms trên 43 request. OPTIONS xuất hiện vì frontend và API khác origin, Authorization và JSON/PATCH không thuộc simple request.")

r.page()
r.h("6. Minh họa kết quả")
r.h("6.1. Xác thực", 2)
r.figure("S03", "Hình S03. Sai mật khẩu: UI hiển thị lỗi và Network ghi nhận POST /auth/tokens 401.", "Thông báo thống nhất không phân biệt sai email hay sai mật khẩu; request chạy trên production.")
r.figure("S04", "Hình S04. Đăng nhập thành công bằng tài khoản sinh viên super-admin.", "Header có Tô Quang Thịnh, email MSSV và vai trò Quản trị viên tối cao.")
r.h("6.2. Hiển thị theo quyền", 2)
r.figure("S05", "Hình S05. user-manager: không có nút Xóa, có nút Vai trò; tự khóa bị vô hiệu.", "Backend vẫn kiểm tra quyền độc lập với việc ẩn nút trên giao diện.")
r.figure("S06", "Hình S06. member chỉ thấy Hồ sơ của tôi và danh sách quyền hiệu lực trống.", "Không có tab Người dùng/Vai trò vì member không có users:read hoặc roles:read.")
r.h("6.3. Quản lý người dùng", 2)
r.figure("S07", "Hình S07. Danh sách lọc active, phân trang và sinh viên ở dòng đầu.", "Dữ liệu gồm sinh viên, các bạn lớp và tài khoản giảng viên demo; STT và tổng số bản ghi hiển thị rõ.")
r.figure("S08", "Hình S08. Validation phía client và lỗi trùng email phía server.", "Các lỗi hiển thị dưới đúng ô; EMAIL_ALREADY_EXISTS được map xuống Email thay vì chỉ báo lỗi chung.")
r.figure("S09", "Hình S09. Gán vai trò: super-admin vượt quyền bị vô hiệu; badge cập nhật sau lưu.", "user-manager gán auditor thành công, bảng được tải lại từ API; không thể chọn super-admin vì thiếu quyền.")
r.h("6.4. Quản lý vai trò", 2)
r.figure("S10", "Hình S10. Vai trò tự tạo Trợ giảng và modal quyền nhóm theo resource.", "Bảng có số người dùng và loại vai trò; modal nhóm permissions, roles, users rõ ràng.")
r.figure("S11", "Hình S11. Xóa role đang dùng trả 409 ROLE_IN_USE.", "Thông báo lỗi và Network DELETE 409 trên bản online; role không bị xóa.")
r.h("6.5. Kỹ thuật", 2)
r.figure("S12", "Hình S12. OPTIONS preflight và các header Access-Control-Allow-* trên production.", "Response 204 cho phép origin GitHub Pages, các method GET/POST/PUT/PATCH/DELETE và headers Authorization/Content-Type.")
r.figure("S13", "Hình S13. Request GET /me có Authorization: Bearer, chỉ giữ 10 ký tự đầu token.", "Token được che theo yêu cầu; request thật trả 200 và access-control-allow-origin đúng origin.")
r.figure("S14", "Hình S14. Giao diện ở viewport điện thoại 390×844.", "Trang không tràn ngang; bảng cuộn trong container và mục tiêu cảm ứng tối thiểu 44px.")

r.page()
r.h("7. Kiểm thử")
r.h("7.1. Kết quả Postman T01–T24 trên bản online", 2)
r.figure("S15", "Hình S15. Newman Collection Runner: 43 requests, 56 assertions, 0 failed.", "Collection chạy với baseUrl production; kết quả trích từ file JSON reporter thật.")
test_rows = [
    ["T01", "401 UNAUTHENTICATED", "401 UNAUTHENTICATED", "Đạt"],
    ["T02", "403 FORBIDDEN", "403 FORBIDDEN", "Đạt"],
    ["T03", "200, meta đúng", "200; page=2, limit=3, totalPages=4", "Đạt"],
    ["T04", "200, chỉ bản ghi khớp", "200; q=nguyen, status=active", "Đạt"],
    ["T05", "400 INVALID_QUERY_PARAMETER", "400 INVALID_QUERY_PARAMETER", "Đạt"],
    ["T06", "201, Location, không passwordHash", "201 Created; đủ Location; không hash", "Đạt"],
    ["T07", "409 EMAIL_ALREADY_EXISTS", "409 EMAIL_ALREADY_EXISTS", "Đạt"],
    ["T08", "400 WEAK_PASSWORD", "400; details issue WEAK_PASSWORD", "Đạt"],
    ["T09", "403 PRIVILEGE_ESCALATION", "403 PRIVILEGE_ESCALATION", "Đạt"],
    ["T10", "200, trường khác giữ nguyên", "200; chỉ phone thay đổi", "Đạt"],
    ["T11", "400 FIELD_NOT_ALLOWED", "400 FIELD_NOT_ALLOWED", "Đạt"],
    ["T12", "403 SELF_ACTION_FORBIDDEN", "403 SELF_ACTION_FORBIDDEN", "Đạt"],
    ["T13", "204, 204, không trùng", "204 cả hai lần; auditor xuất hiện 1 lần", "Đạt"],
    ["T14", "403 PRIVILEGE_ESCALATION", "403 PRIVILEGE_ESCALATION", "Đạt"],
    ["T15", "403 ngay sau gỡ vai trò", "204 khi gỡ; token cũ nhận 403 FORBIDDEN", "Đạt"],
    ["T16", "403 FORBIDDEN", "403 FORBIDDEN", "Đạt"],
    ["T17", "204; GET 404; login 401", "204; GET 404; login 401", "Đạt"],
    ["T18", "404 USER_NOT_FOUND", "404 USER_NOT_FOUND", "Đạt"],
    ["T19", "409 ROLE_CODE_EXISTS", "409 ROLE_CODE_EXISTS", "Đạt"],
    ["T20", "409 SYSTEM_ROLE_PROTECTED", "409 SYSTEM_ROLE_PROTECTED", "Đạt"],
    ["T21", "409 ROLE_IN_USE", "409 ROLE_IN_USE", "Đạt"],
    ["T22", "400 PERMISSION_NOT_FOUND", "400 PERMISSION_NOT_FOUND", "Đạt"],
    ["T23", "403; X-User-Role vô hiệu", "403 FORBIDDEN", "Đạt"],
    ["T24", "400 MALFORMED_JSON", "400 MALFORMED_JSON", "Đạt"],
]
r.table(["#", "Kỳ vọng", "Kết quả thực tế", "Đạt?"], test_rows)
r.h("7.2. Các test chưa đạt", 2)
r.p("Đạt toàn bộ. Không còn test nào chưa đạt trong lần chạy cuối: 43 requests và 56 assertions đều pass.")
r.h("7.3. Kiểm thử bảo mật thủ công", 2)
r.figure("S16", "Hình S16. Member gọi trực tiếp POST /users từ Console và nhận 403 FORBIDDEN.", "Ẩn nút chỉ nhằm cải thiện trải nghiệm. Backend độc lập kiểm tra users:create nên không thể vượt quyền bằng DevTools hay Postman.")

r.page()
r.h("8. Phân tích và giải thích")
r.h("Câu 1. Lần theo một request qua mã nguồn của bạn", 2)
r.p("Thí nghiệm dùng user-manager gán auditor cho một user. Luồng PUT /users/:userId/roles/:roleId đi qua:")
r.table(["Thứ tự", "Hàm / middleware", "Vị trí", "Việc làm với request"], [
    ["1", "CORS + express.json", "backend/server.js:15–22", "Kiểm tra origin và đọc JSON; không nhận quyền từ client"],
    ["2", "connectDatabase (serverless)", "backend/server.js:27–46", "Mở hoặc tái sử dụng kết nối Atlas"],
    ["3", "authenticate", "backend/middleware/auth.js:6–31", "jwt.verify(sub), User.findById().populate(roles), tạo req.permissions"],
    ["4", "requirePermission('roles:assign')", "backend/middleware/auth.js:34–46", "Trả 403 FORBIDDEN nếu thiếu roles:assign"],
    ["5", "loadUser", "backend/routes/users.js:26–35", "Nạp target chưa xóa hoặc trả 404 USER_NOT_FOUND"],
    ["6", "loadRole", "backend/routes/users.js:37–44", "Nạp auditor hoặc trả 404 ROLE_NOT_FOUND"],
    ["7", "missingPermissions", "backend/routes/users.js:184–185; utils/rbac.js:4–6", "So quyền của role với req.permissions để chặn leo thang"],
    ["8", "$addToSet rồi 204", "backend/routes/users.js:186–189", "Thêm role idempotent, không tạo bản trùng"],
])
r.figure("S17", "Hình S17. Log req.permissions của user-manager trước kiểm tra quyền.", "Log thật có sáu quyền: permissions:read, roles:assign, roles:read, users:create, users:read, users:update. Dòng console.log tạm đã bị xóa.")
r.p("Nếu đổi auditor thành super-admin, request dừng ở bước 7: missingPermissions trả các quyền user-manager không có, backend trả 403 PRIVILEGE_ESCALATION trước khi $addToSet. Permalink: " + permalink("backend/routes/users.js", "182-189") + ".")
r.h("Câu 2. Thí nghiệm \"phá\" code", 2)
r.p("Chọn phương án (b): tạm thay backend/routes/users.js:62 từ escapeRegex(String(q.q).trim()) thành String(q.q).trim(). Request q=((( làm MongoDB regex lỗi cú pháp và API trả 500 INTERNAL_ERROR. Khôi phục escapeRegex ở backend/utils/http.js:48, cùng request trả 200 với data rỗng và totalItems=0.")
r.figure("S18", "Hình S18. Bỏ escapeRegex → 500; khôi phục → 200.", "Nếu không thoát, ký tự đặc biệt có thể gây lỗi truy vấn hoặc biểu thức phức tạp/ReDoS. T04 chỉ thử q=nguyen và T05 thử limit nên collection hiện tại chưa phát hiện case này; cần thêm test q=((( khẳng định 200.")
r.h("Câu 3. Đoạn mã khó nhất bạn đã viết", 2)
r.p("Phần khó nhất là fixture Postman cho T13/T15–T22 vì request phụ phải có đúng Authorization và response.status là chuỗi mô tả chứ không phải mã số. Đoạn đã sửa có dạng:")
r.p("pm.sendRequest({\n  url: pm.variables.get(\"baseUrl\") + \"/users\",\n  method: \"POST\",\n  header: { \"Content-Type\": \"application/json\", Authorization: \"Bearer \" + pm.collectionVariables.get(\"adminToken\") },\n  body: { mode: \"raw\", raw: JSON.stringify(fixture) }\n}, (err, res) => {\n  if (res.code === 201) pm.collectionVariables.set(\"victimUserId\", res.json().id);\n});")
r.p("Dòng header là object map nên Authorization và Content-Type được gửi đúng; res.code là số nên assertion so sánh đúng. Bản đầu dùng array object không có key/value nên POST fixture trả 401, còn một số assertion dùng status nên so sánh sai. Newman hiển thị trực tiếp lỗi này. Commit sửa dad323b9dbe92fd92b7f85f6535bd5f533c6e199; sau đó 43 request/56 assertion đều pass. Permalink collection: " + permalink("postman/IT4409-RBAC.postman_collection.json", "1-120") + ".")
r.h("Câu 4. 401 hay 403 trong code của bạn", 2)
r.table(["HTTP", "Vị trí / error.code", "Ý nghĩa"], [
    ["401", "middleware/auth.js:9–24: UNAUTHENTICATED, TOKEN_EXPIRED, INVALID_TOKEN", "Thiếu token, token hỏng/hết hạn hoặc không còn hiệu lực"],
    ["401", "routes/auth.js:26: INVALID_CREDENTIALS", "Sai email/mật khẩu hoặc tài khoản deleted"],
    ["403", "routes/auth.js:27: ACCOUNT_LOCKED", "Credential đúng nhưng tài khoản bị khóa"],
    ["403", "middleware/auth.js:36–42: FORBIDDEN", "Đã xác thực nhưng thiếu permission endpoint"],
    ["403", "routes/users.js:103,185,196: PRIVILEGE_ESCALATION", "Gán/gỡ/cấp quyền vượt quyền của người gọi"],
    ["403", "routes/users.js:147,167,193: SELF_ACTION_FORBIDDEN", "Tự khóa, tự xóa hoặc tự gỡ vai trò"],
])
r.p("Cặp dễ nhầm là INVALID_CREDENTIALS và ACCOUNT_LOCKED: đúng credential nhưng khóa vẫn là 403 vì danh tính đã xác định và trạng thái tài khoản cấm đăng nhập; sai credential là 401. Frontend xử lý 401 tập trung tại frontend/index.html:297–301: xóa token và phát auth:expired; 403 được giữ phiên và gọi reloadMe tại frontend/index.html:869–873 để đồng bộ quyền.")
r.h("Câu 5. Thu hồi quyền có hiệu lực ngay", 2)
r.figure("S19", "Hình S19. B gỡ user-manager của A; A nhận 403 ở request tiếp theo bằng token cũ.", "A trước khi gỡ trả 200; B xóa role trả 204; A sau đó nhận 403 FORBIDDEN. B gán lại role trả 204 và A dùng cùng token trả 200.")
r.p("Nguyên nhân là backend/middleware/auth.js:21–29 nạp lại User.populate('roles') và tạo Set quyền ở mỗi request; JWT tại routes/auth.js:32–35 chỉ chứa sub. Nếu nhúng danh sách quyền vào JWT, token cũ vẫn giữ quyền đến khi hết hạn và thí nghiệm sẽ sai BR-07. Ở A, response 403 kích hoạt reloadMe tại frontend/index.html:872 nên tab/quyền được đồng bộ lại mà không cần đăng nhập lại.")

r.h("Câu 6. Một lỗi thật bạn đã gặp và sửa", 2)
r.table(["Hạng mục", "Nội dung"], [
    ["Triệu chứng", "SyntaxError: Failed to execute 'appendChild' on 'Node': Cannot use import statement outside a module"],
    ["Các giả thuyết đã thử", "Mock kiểm tra JSX thành công nên ban đầu nghi sai cú pháp; mở Chrome thật thấy Babel mới sinh automatic-runtime import"],
    ["Công cụ chẩn đoán", "Chrome Console và Network trên frontend thật, không chỉ jsdom"],
    ["Nguyên nhân gốc", "CDN @babel/standalone không ghim phiên bản dùng runtime mới không tương thích script thường"],
    ["Commit sửa", "33ca7c0dda71d36a55b1e5ee62bd23082d0bcb58 — ghim @babel/standalone@7.28.4 tại frontend/index.html:12"],
    ["Điều rút ra", "Phải kiểm thử trên browser thật và ghim phiên bản CDN; mock không phát hiện khác biệt runtime"],
])
r.h("Câu 7. Một quyết định thiết kế của bạn", 2)
r.p("Tôi chọn sessionStorage thay localStorage cho access token tại frontend/index.html:259–261. sessionStorage giữ token qua reload trong cùng tab nhưng tự xóa khi đóng tab, giảm thời gian tồn tại nếu bị đánh cắp và tránh dùng chung giữa nhiều tab. Đánh đổi là người dùng phải đăng nhập lại khi mở tab mới và token vẫn có thể bị đọc nếu có XSS. localStorage tiện hơn nhưng tồn tại lâu và chia sẻ giữa tabs. Với ứng dụng production lớn hơn, tôi sẽ dùng refresh cookie HttpOnly Secure SameSite và access token trong memory.")
r.h("Câu 8. CORS trên bản triển khai của bạn", 2)
r.p("Origin frontend thật là https://loegaire.github.io. CORS_ORIGINS production là https://loegaire.github.io,http://127.0.0.1:5500,http://localhost:5500; cấu hình allow-list tại backend/server.js:9–22. Các header preflight thực tế:")
r.p("access-control-allow-origin: https://loegaire.github.io\naccess-control-allow-methods: GET,POST,PUT,PATCH,DELETE\naccess-control-allow-headers: Authorization,Content-Type\naccess-control-expose-headers: Location\nvary: Origin")
r.p("Allow-origin chỉ trả origin được phép; allow-methods cho phép CRUD; allow-headers cho JWT và JSON; expose-headers cho phép frontend đọc Location sau 201; vary: Origin giúp cache phân biệt origin. Gọi từ Console của https://example.com bị trình duyệt chặn vì origin không có trong allow-list và response không có allow-origin tương ứng. Postman vẫn gọi được vì CORS là quy tắc bảo vệ do browser thực thi, không phải cơ chế chặn server-to-server hay CLI.")
r.h("Câu 9. Mở rộng yêu cầu (không cần viết code)", 2)
r.p("Thêm facultyId bắt buộc cho User và một collection Faculty nếu cần quản trị khoa. Middleware nạp faculty của caller/target; GET /users phải thêm filter facultyId, còn GET/PATCH/DELETE, gán/gỡ role phải kiểm tra target cùng khoa trước khi thao tác. Super-admin toàn trường được bỏ scope; manager khoa chỉ được role có cờ facultyScope tương ứng. Có thể thêm users:read:faculty, users:update:faculty, roles:assign:faculty hoặc dùng permission cũ kèm phạm vi khoa. BR-02 phải kiểm tra cả quyền và phạm vi: không được gán role toàn trường, chuyển facultyId hay tác động user khoa khác. Rủi ro mới là IDOR khi chỉ kiểm tra role mà quên scope ở một endpoint, lộ danh sách khoa khác và leo thang qua role chung; cần test hai user cùng quyền nhưng khác khoa cho mọi endpoint.")
r.h("Câu 10. Hạn chế và hướng cải thiện", 2)
r.p("Thứ nhất, chỉ có access token một giờ và logout phía client; nếu có thêm một tuần tôi sẽ làm refresh token rotate/revoke bằng hash và cookie HttpOnly. Thứ hai, chưa có audit log nên chưa truy vết ai thay đổi role; tôi sẽ thêm collection AuditLog, ghi actor/action/target/time và trang lọc cho auditor. Thứ ba, offset pagination chậm và dễ trùng/sót khi dữ liệu lớn thay đổi liên tục; tôi sẽ chuyển cursor theo createdAt+_id và thêm index phù hợp. Ngoài ra CDN React/Axios/Babel có rủi ro chuỗi cung ứng nên cần bundle cục bộ/SRI, còn cold start free host có thể giảm bằng instance giữ ấm hoặc gói trả phí.")

r.h("9. Khai báo sử dụng AI")
r.table(["#", "Công cụ", "Mục đích", "Nội dung hỏi", "AI đề xuất", "Kiểm chứng/chỉnh sửa", "File / commit"], [
    ["1", "Kimi qua omp", "Backend và RBAC", "Hiện thực models, routes, seed và business rules", "Code theo đặc tả", "Chạy 68 test, rà soát allow-list, JWT và BR-01–09", "8cac9b1…90bf636"],
    ["2", "Kimi qua omp", "Frontend", "React CDN/Axios, modals, permission UI, responsive", "SPA và jsdom smoke", "Chạy Chrome thật; phát hiện Babel runtime và ghim 7.28.4", "4a1bb1a, 33ca7c0"],
    ["3", "Kimi qua omp", "Test collection", "T01–T24 và fixtures", "Collection và assertions", "Newman phát hiện header/status sai; sửa và chạy lại 56/56", "dad323b"],
    ["4", "Kimi qua omp", "Triển khai", "Vercel, Atlas, Pages, CORS", "Cấu hình serverless và host", "Log FUNCTION_INVOCATION_FAILED; sửa default export và kiểm tra production", "f677540, 7d8e6d4"],
    ["5", "Kimi qua omp", "Bằng chứng và báo cáo", "Log S17–S19, ảnh online, DOCX/PDF", "Cấu trúc báo cáo theo mẫu", "Đối chiếu log, test, permalink; không dùng dữ liệu giả", "c1b045d và commit báo cáo"],
])
r.p("Có gợi ý không phù hợp: Babel không ghim phiên bản gây lỗi browser dù mock pass; fixture Postman ban đầu sai schema header và status/code. Hai lỗi được phát hiện bằng Chrome/Newman thật và sửa trước khi nộp. Các câu phân tích đều dựa vào file, commit và log cụ thể của project.")
r.h("10. Tự đánh giá và bài học")
r.h("10.1. Tự chấm theo thang điểm của đề", 2)
r.table(["Tiêu chí", "Điểm tối đa", "Tự chấm", "Căn cứ"], [
    ["Xác thực", "1.0", "1.0", "T01, /me, S03–S04"],
    ["Người dùng", "2.0", "2.0", "T03–T18, S07–S09"],
    ["RBAC Backend", "2.0", "2.0", "68 test, S17–S19"],
    ["Vai trò", "1.0", "1.0", "T19–T22, S10–S11"],
    ["Chuẩn API", "1.0", "1.0", "Error envelope, CORS, T23–T24, S12–S13"],
    ["Frontend", "2.0", "2.0", "Đủ tabs/modals/interceptor, S04–S14"],
    ["Postman, dữ liệu, vấn đáp", "1.0", "1.0", "56/56 assertions và mục 8"],
    ["Cộng điểm (mở rộng, online)", "+1.0", "+1.0", "Pages + Vercel + Atlas, S00–S02"],
    ["Tổng", "10 (+1)", "10 (+1)", "Tự đánh giá theo bằng chứng hiện có"],
])
r.h("10.2. Bài học", 2)
r.p("Thứ nhất, phân quyền phải nằm ở backend: S16 chứng minh member vẫn bị 403 khi gọi fetch trực tiếp dù UI ẩn nút. Thứ hai, JWT chỉ nên chứa danh tính nếu yêu cầu thu hồi ngay: S19 cho thấy việc populate role mỗi request làm token cũ mất quyền ngay. Thứ ba, mã lỗi và HTTP status phải nhất quán: 401/403 được xử lý khác nhau trong interceptor giúp UX rõ và tránh đăng xuất sai. Nếu làm lại, tôi sẽ viết test trình duyệt sớm hơn và chuẩn bị Postman fixture theo chiều request thật ngay từ đầu để phát hiện lỗi CDN/helper sớm.")
r.h("Cam kết")
r.p("Tôi cam kết báo cáo và mã nguồn nộp kèm là kết quả làm việc của cá nhân tôi; mọi sự hỗ trợ từ tài liệu và công cụ AI đã được khai báo đầy đủ ở mục 9. Tôi hiểu rằng giảng viên có thể kiểm tra lại bất kỳ nội dung nào trong báo cáo khi vấn đáp.")
r.p("Hà Nội, ngày 08 tháng 12 năm 2026")
r.p("Sinh viên (ký và ghi rõ họ tên)\n\nTô Quang Thịnh")

missing = [f"S{i:02d}.png" for i in range(20) if not (IMAGES / f"S{i:02d}.png").exists()]
if missing:
    raise SystemExit("Missing evidence images: " + ", ".join(missing))
r.save()
