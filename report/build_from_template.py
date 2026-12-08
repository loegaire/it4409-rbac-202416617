from pathlib import Path
import subprocess
from docx import Document
from docx.shared import Cm
from docx.text.paragraph import Paragraph
from docx.table import Table
from PIL import Image

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "Ex3-RBAC-Template.docx"
IMAGES = ROOT / "screenshots"
COMMIT = "c1b045dbdf105457362bb9b264921b5ed3a869d9"
REPO = "https://github.com/loegaire/it4409-rbac-202416617"
API = "https://it4409-rbac-202416617-api.vercel.app/api/v1"
FRONTEND = "https://loegaire.github.io/it4409-rbac-202416617/"

if not SOURCE.exists():
    raise SystemExit(f"Original template not found: {SOURCE}")
doc = Document(SOURCE)
tables = list(doc.tables)


def set_cell(table, row, col, text):
    tables[table].cell(row, col).text = str(text).replace("ờ i", "ời")


def fill_column(table, col, values, start=1):
    for row, value in enumerate(values, start):
        set_cell(table, row, col, value)


def set_paragraph_contains(search, text):
    for paragraph in doc.paragraphs:
        if search in paragraph.text:
            paragraph.text = text.replace("ờ i", "ời")
            return paragraph
    raise KeyError(search)


def insert_image(table, name):
    path = IMAGES / f"{name}.png"
    if not path.exists():
        raise FileNotFoundError(path)
    cell = tables[table].cell(0, 0)
    cell.text = ""
    with Image.open(path) as image:
        width_px, height_px = image.size
    width = 16.0
    height = width * height_px / width_px
    if height > 20:
        height = 20
        width = height * width_px / height_px
    cell.paragraphs[0].add_run().add_picture(str(path), width=Cm(width))


# Student information (original table 0).
student = ["Tô Quang Thịnh", "202416617", "IT4409 / 2026.1", "202416617@sis.hust.edu.vn", "Bài tập cá nhân (không có nhóm)", "Giảng viên phụ trách IT4409", "08/12/2026"]
fill_column(0, 1, student)

# 1.1 Links (original table 2).
links = [
    [REPO, "Public"],
    [COMMIT, "Commit code và hướng dẫn triển khai"],
    [FRONTEND, "GitHub Pages"],
    [API, "Vercel production"],
    [REPO + "/blob/" + COMMIT + "/postman/IT4409-RBAC.postman_collection.json", "T01–T24"],
    ["Không có", "Không bắt buộc"],
]
fill_column(2, 1, [v[0] for v in links])
fill_column(2, 2, [v[1] for v in links])

# 1.2 Lecturer accounts (original table 3).
accounts = [
    ["gv.admin@rbac.local", "Lecturer@2026"],
    ["gv.manager@rbac.local", "Lecturer@2026"],
    ["gv.auditor@rbac.local", "Lecturer@2026"],
    ["gv.member@rbac.local", "Lecturer@2026"],
]
fill_column(3, 1, [v[0] for v in accounts])
fill_column(3, 2, [v[1] for v in accounts])

# 1.3 Environment (original table 4).
environment = [
    "v24.23.0",
    "express 5.2.1 / mongoose 8.20.1",
    "MongoDB Atlas M0, AWS Singapore, database it4409_rbac",
    "Vercel Hobby – serverless function",
    "GitHub Pages – React 18 CDN, Babel 7.28.4, Axios",
]
fill_column(4, 1, environment)

# 2.1 Features (original table 5).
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
for row, feature in enumerate(features, 1):
    set_cell(5, row, 1, feature)
    set_cell(5, row, 2, "Hoàn thành")
    set_cell(5, row, 3, "Đã kiểm chứng")

# 2.2 Summary (original table 6).
set_cell(6, 0, 0, "Trả lờ i:\nSản phẩm là một IAM Portal fullstack quản lý ngườ i dùng, vai trò và danh mục quyền cố định. Backend dùng JWT chỉ chứa sub và luôn tra quyền từ MongoDB ở mỗi request nên thu hồi có hiệu lực ngay. Frontend có đủ màn hình theo quyền, validation, modal và responsive. Phần tự tin nhất là ma trận RBAC, chống leo thang và bảo vệ super-admin cuối cùng. Toàn bộ 68 test tích hợp và 56 assertion Newman trên production đều đạt. Giới hạn chính là chưa có refresh token, nhật ký kiểm toán và phân trang cursor cho dữ liệu rất lớn. Bản free hosting có thể khởi động chậm ở request đầu tiên sau thờ i gian nhàn rỗi.")

# 3.1 Development log (original table 7).
log_rows = [
    ["06/12", "Models, auth và HTTP/RBAC utils", "3.5", "8cac9b1 / f3bc699", "Chuẩn hóa DTO, allow-list và JWT chỉ chứa sub"],
    ["06/12", "Users, roles và gán/gỡ vai trò", "3.5", "92ecfa2 / ae67762", "BR-02/03/04 và idempotent"],
    ["06/12", "Server và deterministic seed", "1.0", "90bf636", "Dữ liệu thật và thứ tự sinh viên"],
    ["06/12", "Frontend React/Axios", "3.0", "4a1bb1a", "Đồng bộ UI theo quyền và lỗi từng trường"],
    ["06/12", "68 test và Postman T01–T24", "2.0", "175ab9e / 071b8bb", "Cô lập MongoDB và fixture độc lập"],
    ["07–08/12", "Deploy, kiểm thử online, bằng chứng", "4.0", "7d8e6d4 / dad323b", "Sửa export, Babel và fixture"],
]
for r, values in enumerate(log_rows, 1):
    for c, value in enumerate(values):
        set_cell(7, r, c, value)
for c, value in enumerate(["", "Tổng thờ i gian", "17.0", "", "Theo nhật ký công việc"]):
    set_cell(7, 7, c, value)

# 3.2 and 3.3 Commit history and directory tree.
set_paragraph_contains("[dán kết quả tại đây]", "c1b045d docs: add deployment and verification guide\ndad323b test: make Postman fixtures deterministic online\n7d8e6d4 fix: export Express handler for Vercel runtime\nb12a4f3 fix: place student first in seeded user list\n33ca7c0 fix: pin Babel runtime for browser JSX\nf677540 feat: configure Vercel and GitHub Pages deployment\n071b8bb test: add Postman collection for T01-T24\n175ab9e test: cover RBAC rules and API edge cases\n90bf636 feat: wire Express server and deterministic seed\nae67762 feat: implement role and permission administration\n92ecfa2 feat: implement user management and role assignment\nf3bc699 feat: implement JWT authentication and profile\n8cac9b1 feat: add RBAC data models and API utilities\n4a1bb1a feat: build permission-aware React frontend\n52b6829 chore: initialize RBAC assignment workspace")
set_paragraph_contains("[dán cây thư mục tại đây]", ".github/workflows/pages.yml\nbackend/middleware/auth.js\nbackend/models/{Permission,Role,User}.js\nbackend/routes/{auth,users,roles,permissions}.js\nbackend/test/{auth,roles,users}.test.js, helpers.js\nbackend/utils/{http,rbac}.js\nbackend/{server,seed}.js, vercel.json, .env.example\nfrontend/index.html, README.md\npostman/IT4409-RBAC.postman_collection.json\nreport/build_from_template.py, content.md, screenshots/S00.png…S19.png\npackage.json, README.md")

# 4. Architecture (original tables 8–10).
insert_image(8, "S00")
differences = [
    ["Mật khẩu database mẫu bằng MSSV", "Username MSSV, mật khẩu ngẫu nhiên mạnh; chỉ readWrite@it4409_rbac", "Không đặt credential yếu khi Network Access mở cho Vercel"],
    ["CDN và export serverless không quy định", "Ghim Babel 7.28.4; default export function và giữ .app", "Tránh automatic-runtime import và tương thích Vercel/test"],
]
for r, values in enumerate(differences, 1):
    for c, value in enumerate(values, 1):
        set_cell(9, r, c, value)
endpoint_rows = [
    ["backend/routes/auth.js:11–37", "công khai"],
    ["backend/routes/auth.js:39–43", "đã đăng nhập"],
    ["backend/routes/users.js:46–72", "users:read"],
    ["backend/routes/users.js:74–123", "users:create (+ roles:assign khi chọn role)"],
    ["backend/routes/users.js:130–162", "users:update"],
    ["backend/routes/users.js:164–174", "users:delete"],
    ["backend/routes/users.js:182–189", "roles:assign"],
    ["backend/routes/users.js:191–202", "roles:assign"],
    ["backend/routes/roles.js:67–94", "roles:create"],
    ["backend/routes/roles.js:130–150", "roles:update"],
    ["backend/routes/roles.js:114–121", "roles:delete"],
]
fill_column(10, 1, [v[0] for v in endpoint_rows])
fill_column(10, 2, [v[1] for v in endpoint_rows])

# 5. Deployment (original tables 11–18).
set_cell(11, 0, 0, "Trả lờ i:\nGitHub Pages phục vụ frontend tĩnh, Vercel chạy Express dưới dạng serverless và Atlas M0 lưu dữ liệu. Ba nền tảng có gói free, HTTPS và không cần quản trị VM. Vercel có thể cold start và có giới hạn invocation; Atlas M0 giới hạn 512 MB; Pages chỉ phục vụ nội dung tĩnh. Tôi cache promise kết nối MongoDB qua backend/server.js:26–46 để giảm số lần mở kết nối và chấp nhận độ trễ cold start của gói free.")
env_rows = [
    ["Kết nối database", "Local dùng MongoDB 127.0.0.1:27018; host dùng Atlas URI bí mật"],
    ["Ký và kiểm tra JWT", "Giá trị ngẫu nhiên riêng, lưu .env và Vercel Secret"],
    ["Origin được phép", "Host có https://loegaire.github.io; local có 127.0.0.1:5500 và localhost:5500"],
    ["Thờ i hạn access token", "3600 giây ở cả hai"],
]
for r, values in enumerate(env_rows, 1):
    set_cell(12, r, 1, values[0])
    set_cell(12, r, 2, values[1])
set_cell(13, 0, 0, "Trả lờ i:\n1) Tạo Atlas M0 AWS Singapore và user 202416617 chỉ có readWrite@it4409_rbac. 2) Thêm Network Access 0.0.0.0/0 cho IP động của Vercel. 3) Chạy npm run seed với MONGODB_URI trỏ Atlas, xác nhận 10 quyền, 5 role, 10 user. 4) Tạo Vercel project từ backend/, cấu hình bốn biến môi trường production và deploy backend/server.js bằng @vercel/node. 5) Đặt repository variable RBAC_API_BASE rồi chạy workflow Pages; workflow chỉ thay API base trong dist, không sửa component. 6) Đăng nhập bốn vai trò, kiểm tra CORS và chạy Newman production.")
insert_image(14, "S01")
insert_image(15, "S02")
incident = [
    ["FUNCTION_INVOCATION_FAILED; log: Invalid export found in module /var/task/server.js. The default export must be a function or server."],
    ["Đọc Vercel function logs của request /api/v1/users và /auth/tokens"],
    ["module.exports = { app } là object; @vercel/node yêu cầu default export là function/server"],
    ["Commit 7d8e6d48bf4401ffc85bd837c16b572cabc28771: module.exports = app; module.exports.app = app; deploy lại và kiểm tra 200/CORS"],
]
fill_column(16, 1, incident)
metrics = [
    ["4.2 giây", "07/12/2026, lần chạy Newman đầu"],
    ["912 ms, 228 B", "08/12/2026"],
    ["2.461 giây, 3.55 KB", "08/12/2026"],
    ["1.390 giây, 3.55 KB", "08/12/2026"],
    ["3 request: GET users, GET roles, PATCH user", "Kiểm tra trên production"],
]
fill_column(17, 1, [v[0] for v in metrics])
fill_column(17, 2, [v[1] for v in metrics])
set_cell(18, 0, 0, "Trả lờ i:\nHai phép đo limit có cùng kích thước vì database chỉ có 10 user nên limit=100 không trả thêm bản ghi; thờ i gian phụ thuộc mạng và serverless nên không dùng một lần đo để kết luận limit lớn nhanh hơn. Newman đo trung bình 1084 ms trên 43 request. OPTIONS xuất hiện vì frontend và API khác origin, Authorization và JSON/PATCH không thuộc simple request.")

# 6. Screenshots in their original placeholder tables.
for table_index, image_name in [(19, "S03"), (20, "S04"), (21, "S05"), (22, "S06"), (23, "S07"), (24, "S08"), (25, "S09"), (26, "S10"), (27, "S11"), (28, "S12"), (29, "S13"), (30, "S14")]:
    insert_image(table_index, image_name)

# 7. Online test evidence and results (original tables 31–35).
insert_image(31, "S15")
test_results = [
    "401 UNAUTHENTICATED", "403 FORBIDDEN", "200; page=2, limit=3, totalPages=4", "200; q=nguyen, status=active",
    "400 INVALID_QUERY_PARAMETER", "201 Created; Location; không hash", "409 EMAIL_ALREADY_EXISTS", "400 WEAK_PASSWORD",
    "403 PRIVILEGE_ESCALATION", "200; chỉ phone thay đổi", "400 FIELD_NOT_ALLOWED", "403 SELF_ACTION_FORBIDDEN",
    "204 cả hai lần; auditor xuất hiện 1 lần", "403 PRIVILEGE_ESCALATION", "204 khi gỡ; token cũ nhận 403 FORBIDDEN",
    "403 FORBIDDEN", "204; GET 404; login 401", "404 USER_NOT_FOUND", "409 ROLE_CODE_EXISTS",
    "409 SYSTEM_ROLE_PROTECTED", "409 ROLE_IN_USE", "400 PERMISSION_NOT_FOUND", "403 FORBIDDEN", "400 MALFORMED_JSON",
]
fill_column(32, 2, test_results)
for row in range(1, 25):
    set_cell(32, row, 3, "Đạt")
set_cell(33, 0, 0, "Trả lờ i:\nĐạt toàn bộ. Không còn test nào chưa đạt trong lần chạy cuối: 43 requests và 56 assertions đều pass.")
insert_image(34, "S16")
set_cell(35, 0, 0, "Trả lờ i:\nKết quả đúng mong đợi: member nhận 403 FORBIDDEN khi gọi POST /users trực tiếp. Ẩn nút chỉ nhằm cải thiện trải nghiệm; backend độc lập kiểm tra users:create nên không thể vượt quyền bằng DevTools hay Postman.")

# 8. Analysis (original tables 36–49).
request_steps = [
    ["CORS, JSON, connectDatabase", "server.js:15–46", "Kiểm tra origin, đọc JSON và mở/tái sử dụng kết nối Atlas"],
    ["authenticate + requirePermission", "middleware/auth.js:6–46", "jwt.verify(sub), populate roles, tạo req.permissions và kiểm tra roles:assign"],
    ["loadUser + loadRole", "routes/users.js:26–44", "Nạp target user chưa xóa và role auditor; trả 404 nếu không tồn tại"],
    ["missingPermissions + $addToSet", "routes/users.js:184–189", "Chặn leo thang rồi gán role idempotent và trả 204"],
]
for r, values in enumerate(request_steps, 1):
    for c, value in enumerate(values, 1):
        set_cell(36, r, c, value)
insert_image(37, "S17")
set_cell(38, 0, 0, "Trả lờ i:\nNếu thay auditor bằng super-admin, request dừng ở bước missingPermissions trước khi $addToSet. Backend trả 403 PRIVILEGE_ESCALATION vì user-manager không có đủ quyền của super-admin. Log S17 có sáu quyền: permissions:read, roles:assign, roles:read, users:create, users:read, users:update. Permalink: " + REPO + "/blob/" + COMMIT + "/backend/routes/users.js#L182-L189.")
insert_image(39, "S18")
set_cell(40, 0, 0, "Trả lờ i:\nTôi tạm thay backend/routes/users.js:62 từ escapeRegex(String(q.q).trim()) thành String(q.q).trim(). Request q=((( làm MongoDB regex lỗi cú pháp và API trả 500 INTERNAL_ERROR. Khôi phục escapeRegex ở backend/utils/http.js:48, cùng request trả 200 với data rỗng và totalItems=0. Nếu không thoát, ký tự đặc biệt có thể gây lỗi truy vấn hoặc ReDoS. T04 chỉ thử q=nguyen và T05 thử limit nên collection chưa phát hiện case này; cần thêm test q=((( khẳng định 200.")
set_paragraph_contains("[dán đoạn mã]", "pm.sendRequest({\n  url: pm.variables.get(\"baseUrl\") + \"/users\",\n  method: \"POST\",\n  header: { \"Content-Type\": \"application/json\", Authorization: \"Bearer \" + pm.collectionVariables.get(\"adminToken\") },\n  body: { mode: \"raw\", raw: JSON.stringify(fixture) }\n}, (err, res) => {\n  if (res.code === 201) pm.collectionVariables.set(\"victimUserId\", res.json().id);\n});")
set_cell(41, 0, 0, "Trả lờ i:\nDòng header là object map nên Authorization và Content-Type được gửi đúng; res.code là số nên assertion so sánh đúng. Bản đầu dùng array object không có key/value nên POST fixture trả 401, còn một số assertion dùng status nên so sánh sai. Newman hiển thị trực tiếp lỗi này. Commit sửa dad323b9dbe92fd92b7f85f6535bd5f533c6e199; sau đó 43 request/56 assertion đều pass. Permalink: " + REPO + "/blob/" + COMMIT + "/postman/IT4409-RBAC.postman_collection.json.")
set_cell(42, 0, 0, "Trả lờ i:\n401: middleware/auth.js:9–24 (UNAUTHENTICATED, TOKEN_EXPIRED, INVALID_TOKEN) và routes/auth.js:26 (INVALID_CREDENTIALS). 403: routes/auth.js:27 (ACCOUNT_LOCKED), middleware/auth.js:36–42 (FORBIDDEN), routes/users.js:103,185,196 (PRIVILEGE_ESCALATION), routes/users.js:147,167,193 (SELF_ACTION_FORBIDDEN). Sai credential là 401; đúng credential nhưng tài khoản bị khóa là 403 vì danh tính đã xác định và trạng thái cấm đăng nhập. Frontend xử lý 401 tại frontend/index.html:297–301 bằng xóa token và phát auth:expired; 403 được giữ phiên và gọi reloadMe tại frontend/index.html:869–873.")
insert_image(43, "S19")
set_cell(44, 0, 0, "Trả lờ i:\nbackend/middleware/auth.js:21–29 nạp lại User.populate('roles') và tạo Set quyền ở mỗi request; JWT tại routes/auth.js:32–35 chỉ chứa sub. Nếu nhúng quyền vào JWT, token cũ vẫn giữ quyền đến khi hết hạn và vi phạm BR-07. Ở A, response 403 kích hoạt reloadMe tại frontend/index.html:872 nên tab/quyền được đồng bộ lại mà không cần đăng nhập lại. S19 ghi nhận 200 trước khi gỡ, 204 khi gỡ, 403 bằng token cũ và 200 sau khi gán lại.")
q6_rows = [
    ["SyntaxError: Failed to execute 'appendChild' on 'Node': Cannot use import statement outside a module"],
    ["Mock kiểm tra JSX thành công nên ban đầu nghi sai cú pháp; mở Chrome thật thấy Babel mới sinh automatic-runtime import"],
    ["Chrome Console và Network trên frontend thật, không chỉ jsdom"],
    ["CDN @babel/standalone không ghim phiên bản dùng runtime mới không tương thích script thường"],
    ["33ca7c0dda71d36a55b1e5ee62bd23082d0bcb58 — ghim @babel/standalone@7.28.4 tại frontend/index.html:12"],
    ["Phải kiểm thử trên browser thật và ghim phiên bản CDN; mock không phát hiện khác biệt runtime"],
]
fill_column(45, 1, q6_rows)
set_cell(46, 0, 0, "Trả lờ i:\nTôi chọn sessionStorage thay localStorage tại frontend/index.html:259–261. sessionStorage giữ token qua reload trong cùng tab nhưng tự xóa khi đóng tab, giảm thờ i gian tồn tại nếu bị đánh cắp và tránh dùng chung giữa tabs. Đánh đổi là phải đăng nhập lại khi mở tab mới và token vẫn có thể bị đọc nếu có XSS. localStorage tiện hơn nhưng tồn tại lâu và chia sẻ giữa tabs. Với ứng dụng production lớn hơn, tôi sẽ dùng refresh cookie HttpOnly Secure SameSite và access token trong memory.")
set_cell(47, 0, 0, "Trả lờ i:\nOrigin frontend thật là https://loegaire.github.io. CORS_ORIGINS production là https://loegaire.github.io,http://127.0.0.1:5500,http://localhost:5500; cấu hình tại backend/server.js:9–22. Preflight có access-control-allow-origin: https://loegaire.github.io; allow-methods: GET,POST,PUT,PATCH,DELETE; allow-headers: Authorization,Content-Type; expose-headers: Location; vary: Origin. Các header cho phép origin/method/header CRUD, cho frontend đọc Location và giúp cache phân biệt origin. Gọi từ https://example.com bị browser chặn vì origin không được phép; Postman vẫn gọi được vì CORS do browser thực thi chứ không phải cơ chế chặn CLI/server-to-server.")
set_cell(48, 0, 0, "Trả lờ i:\nThêm facultyId bắt buộc cho User và collection Faculty nếu cần. Middleware nạp faculty của caller/target; GET /users thêm filter facultyId, còn GET/PATCH/DELETE, gán/gỡ role phải kiểm tra target cùng khoa. Super-admin toàn trường được bỏ scope; manager khoa chỉ được role có facultyScope tương ứng. Có thể thêm users:read:faculty, users:update:faculty, roles:assign:faculty hoặc dùng permission cũ kèm phạm vi khoa. BR-02 phải kiểm tra cả quyền và phạm vi, cấm chuyển facultyId hay tác động user khoa khác. Rủi ro là IDOR khi quên scope ở một endpoint, lộ dữ liệu khoa khác và leo thang qua role chung; cần test hai user cùng quyền nhưng khác khoa cho mọi endpoint.")
set_cell(49, 0, 0, "Trả lờ i:\nThứ nhất, chỉ có access token một giờ và logout phía client; nếu có thêm một tuần tôi sẽ làm refresh token rotate/revoke bằng hash và cookie HttpOnly. Thứ hai, chưa có audit log nên chưa truy vết ai thay đổi role; tôi sẽ thêm collection AuditLog, ghi actor/action/target/time và trang lọc cho auditor. Thứ ba, offset pagination chậm và dễ trùng/sót khi dữ liệu lớn thay đổi liên tục; tôi sẽ chuyển cursor theo createdAt+_id và thêm index phù hợp. Ngoài ra CDN React/Axios/Babel có rủi ro chuỗi cung ứng nên cần bundle cục bộ/SRI, còn cold start free host có thể giảm bằng instance giữ ấm hoặc gói trả phí.")

# 9. AI declaration (original tables 50–51).
ai_rows = [
    ["Kimi / Coding agent", "Backend, RBAC và test (không bao gồm frontend/kiến trúc)", "Models, routes, seed và business rules", "Code theo đặc tả", "Chạy 68 test, rà soát allow-list, JWT và BR-01–09", "8cac9b1…90bf636, 175ab9e"],
    ["Kimi / Coding agent", "Triển khai và kiểm thử online", "Vercel, Atlas, Pages, CORS, Newman", "Cấu hình serverless và host", "Sửa export, Babel và fixture; 56/56 assertion", "f677540, 7d8e6d4, 33ca7c0, dad323b"],
    ["Kimi / Coding agent", "Bằng chứng và báo cáo", "Log S17–S19, ảnh online, chỉnh mẫu DOCX", "Cấu trúc báo cáo theo mẫu", "Đối chiếu log, test, permalink; không dùng dữ liệu giả", "c1b045d và commit báo cáo"],
]
for r, values in enumerate(ai_rows, 1):
    for c, value in enumerate(values, 1):
        set_cell(50, r, c, value)
set_cell(51, 0, 0, "Trả lờ i:\nPhân chia trách nhiệm: Frontend và kiến trúc hệ thống do tôi (Tô Quang Thịnh) thiết kế và hiện thực. Coding agent hỗ trợ backend/test, triển khai, bằng chứng và báo cáo. Có gợi ý không phù hợp: Babel không ghim phiên bản gây lỗi browser dù mock pass; fixture Postman ban đầu sai schema header và status/code. Hai lỗi được phát hiện bằng Chrome/Newman thật và sửa trước khi nộp.")

# 10. Self assessment and lessons (original tables 52–53).
score_rows = [
    ["1.0", "1.0", "T01, /me, S03–S04"],
    ["2.0", "2.0", "T03–T18, S07–S09"],
    ["2.0", "2.0", "68 test, S17–S19"],
    ["1.0", "1.0", "T19–T22, S10–S11"],
    ["1.0", "1.0", "Error envelope, CORS, T23–T24, S12–S13"],
    ["2.0", "2.0", "Đủ tabs/modals/interceptor, S04–S14"],
    ["1.0", "1.0", "56/56 assertions và mục 8"],
    ["+1.0", "+1.0", "Pages + Vercel + Atlas, S00–S02"],
    ["10 (+1)", "10 (+1)", "Tự đánh giá theo bằng chứng hiện có"],
]
for r, values in enumerate(score_rows, 1):
    for c, value in enumerate(values, 1):
        set_cell(52, r, c, value)
set_cell(53, 0, 0, "Trả lờ i:\nThứ nhất, phân quyền phải nằm ở backend: S16 chứng minh member vẫn bị 403 khi gọi fetch trực tiếp dù UI ẩn nút. Thứ hai, JWT chỉ nên chứa danh tính nếu yêu cầu thu hồi ngay: S19 cho thấy populate role mỗi request làm token cũ mất quyền ngay. Thứ ba, mã lỗi và HTTP status phải nhất quán: 401/403 được xử lý khác nhau trong interceptor giúp UX rõ và tránh đăng xuất sai. Nếu làm lại, tôi sẽ viết test trình duyệt sớm hơn và chuẩn bị Postman fixture theo chiều request thật ngay từ đầu.")
set_paragraph_contains("Hà Nội, ngày [dd] tháng [mm] năm [yyyy]", "Hà Nội, ngày 08 tháng 12 năm 2026")
set_paragraph_contains("[Họ và tên]", "Tô Quang Thịnh")

# Remove only the template tutorial; keep all assessed sections and original styling.
body_children = list(doc.element.body.iterchildren())
for child in body_children[13:37]:
    doc.element.body.remove(child)

# Check all evidence and remaining placeholders before writing.
missing = [f"S{i:02d}.png" for i in range(20) if not (IMAGES / f"S{i:02d}.png").exists()]
if missing:
    raise SystemExit("Missing evidence images: " + ", ".join(missing))
remaining = []
for paragraph in doc.paragraphs:
    if any(token in paragraph.text for token in ["[TRẢ LỜI]", "[ẢNH", "[Họ và tên]", "[MSSV]", "[dán", "[dd]"]):
        remaining.append(paragraph.text)
for table in doc.tables:
    for row in table.rows:
        for cell in row.cells:
            if any(token in cell.text for token in ["[TRẢ LỜI]", "[ẢNH", "[Họ và tên]", "[MSSV]", "[dán", "[dd]"]):
                remaining.append(cell.text)
if remaining:
    raise SystemExit("Unfilled placeholders: " + " | ".join(remaining))

# Export a text companion from the same edited template.
lines = []
for child in doc.element.body.iterchildren():
    if child.tag.endswith("}p"):
        text = Paragraph(child, doc).text.strip()
        if text:
            lines.append(text)
    elif child.tag.endswith("}tbl"):
        table = Table(child, doc)
        for row in table.rows:
            values = [cell.text.replace("\n", " / ") for cell in row.cells]
            if any(values):
                lines.append("| " + " | ".join(values) + " |")
(ROOT / "content.md").write_text("\n\n".join(lines), encoding="utf-8")

target = ROOT / "202416617_ToQuangThinh_Ex4_RBAC.docx"
doc.save(target)
subprocess.run(["libreoffice", "--headless", "--convert-to", "pdf", "--outdir", str(ROOT), str(target)], check=True)
print(f"Created {target.name} from original template {SOURCE.name}")
