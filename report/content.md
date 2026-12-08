ĐẠI HỌC BÁCH KHOA HÀ NỘI

TRƯỜNG CÔNG NGHỆ THÔNG TIN VÀ TRUYỀN THÔNG

BÁO CÁO CÁ NHÂN

BÀI TẬP FULLSTACK – QUẢN LÝ NGƯỜI DÙNG VÀ PHÂN QUYỀN RBAC

Học phần: Công nghệ Web và Dịch vụ trực tuyến (IT4409)

| Thông tin | Nội dung |

| Họ và tên | Tô Quang Thịnh |

| MSSV | 202416617 |

| Lớp / Mã lớp học | IT4409 / 2026.1 |

| Email sinh viên | 202416617@sis.hust.edu.vn |

| Nhóm BTL (nếu có) | Bài tập cá nhân (không có nhóm) |

| Giảng viên | Giảng viên phụ trách IT4409 |

| Ngày nộp | 08/12/2026 |

MỤC LỤC

1. Thông tin nộp bài

1.1. Đường dẫn

| Hạng mục | Đường dẫn | Ghi chú |

| Repository mã nguồn (GitHub/GitLab) | https://github.com/loegaire/it4409-rbac-202416617 | Public |

| Commit được chấm (hash đầy đủ) | c1b045dbdf105457362bb9b264921b5ed3a869d9 | Commit code và hướng dẫn triển khai |

| Frontend (bản online) | https://loegaire.github.io/it4409-rbac-202416617/ | GitHub Pages |

| Backend – Base URL | https://it4409-rbac-202416617-api.vercel.app/api/v1 | Vercel production |

| Postman collection (file .json trong repo hoặc link chia sẻ) | https://github.com/loegaire/it4409-rbac-202416617/blob/c1b045dbdf105457362bb9b264921b5ed3a869d9/postman/IT4409-RBAC.postman_collection.json | T01–T24 |

| Video demo (không bắt buộc, ≤ 5 phút) | Không có | Không bắt buộc |

1.2. Tài khoản để giảng viên kiểm tra trên bản online

Tạo riêng 4 tài khoản cho giảng viên (không dùng mật khẩu cá nhân của bạn). Không xóa, khóa hay đổi mật khẩu các tài khoản này cho đến khi có điểm.

| Vai trò | Email | Mật khẩu |

| super-admin | gv.admin@rbac.local | Lecturer@2026 |

| user-manager | gv.manager@rbac.local | Lecturer@2026 |

| auditor | gv.auditor@rbac.local | Lecturer@2026 |

| member | gv.member@rbac.local | Lecturer@2026 |

1.3. Môi trường

| Thành phần | Phiên bản / Dịch vụ |

| Node.js (máy phát triển) | v24.23.0 |

| Express / Mongoose (theo package.json) | express 5.2.1 / mongoose 8.20.1 |

| CSDL | MongoDB Atlas M0, AWS Singapore, database it4409_rbac |

| Nơi chạy Backend | Vercel Hobby – serverless function |

| Nơi chạy Frontend | GitHub Pages – React 18 CDN, Babel 7.28.4, Axios |

2. Tổng quan kết quả

2.1. Bảng hoàn thành chức năng

Ghi Hoàn thành / Một phần / Chưa làm. Với "Một phần", ghi rõ phần thiếu trong cột Ghi chú.

| # | Chức năng | Trạng thái | Ghi chú |

| 1 | Đăng nhập POST /auth/tokens, GET /me | Hoàn thành | Đã kiểm chứng |

| 2 | Middleware authenticate, requirePermission ở mọi endpoint | Hoàn thành | Đã kiểm chứng |

| 3 | GET /users: tìm kiếm, lọc trạng thái/vai trò, sắp xếp, phân trang | Hoàn thành | Đã kiểm chứng |

| 4 | POST /users: allow-list, mật khẩu mạnh, vai trò mặc định, chống leo thang | Hoàn thành | Đã kiểm chứng |

| 5 | PATCH /users/:userId: cập nhật một phần, khóa/mở khóa, BR-03/BR-04 | Hoàn thành | Đã kiểm chứng |

| 6 | DELETE /users/:userId: xóa mềm | Hoàn thành | Đã kiểm chứng |

| 7 | Gán / gỡ vai trò idempotent, chống leo thang | Hoàn thành | Đã kiểm chứng |

| 8 | CRUD vai trò, thay bộ quyền, BR-05/BR-06 | Hoàn thành | Đã kiểm chứng |

| 9 | GET /permissions, GET /roles/:roleId/permissions | Hoàn thành | Đã kiểm chứng |

| 10 | Định dạng lỗi thống nhất, đúng mã trạng thái | Hoàn thành | Đã kiểm chứng |

| 11 | Frontend: đăng nhập, Axios interceptor, xử lý 401 tập trung | Hoàn thành | Đã kiểm chứng |

| 12 | Frontend: hiển thị theo quyền | Hoàn thành | Đã kiểm chứng |

| 13 | Frontend: Người dùng, modal Thêm/Sửa/Gán vai trò | Hoàn thành | Đã kiểm chứng |

| 14 | Frontend: Vai trò, modal Vai trò | Hoàn thành | Đã kiểm chứng |

| 15 | Responsive dưới 768px | Hoàn thành | Đã kiểm chứng |

| 16 | Triển khai online Frontend + Backend + CSDL | Hoàn thành | Đã kiểm chứng |

| 17 | Phần mở rộng: triển khai online, Newman và serverless connection cache | Hoàn thành | Đã kiểm chứng |

2.2. Tóm tắt (5–8 câu)

| Trả lời: / Sản phẩm là một IAM Portal fullstack quản lý người dùng, vai trò và danh mục quyền cố định. Backend dùng JWT chỉ chứa sub và luôn tra quyền từ MongoDB ở mỗi request nên thu hồi có hiệu lực ngay. Frontend có đủ màn hình theo quyền, validation, modal và responsive. Phần tự tin nhất là ma trận RBAC, chống leo thang và bảo vệ super-admin cuối cùng. Toàn bộ 68 test tích hợp và 56 assertion Newman trên production đều đạt. Giới hạn chính là chưa có refresh token, nhật ký kiểm toán và phân trang cursor cho dữ liệu rất lớn. Bản free hosting có thể khởi động chậm ở request đầu tiên sau thời gian nhàn rỗi. |

3. Quá trình phát triển

3.1. Nhật ký thực hiện

Ghi theo thực tế, tối thiểu 6 dòng. Cột "Commit" ghi hash ngắn (7 ký tự) của commit kết thúc công việc đó.

| Ngày | Công việc | Thời gian (giờ) | Commit | Khó khăn gặp phải |

| 06/12 | Models, auth và HTTP/RBAC utils | 3.5 | 8cac9b1 / f3bc699 | Chuẩn hóa DTO, allow-list và JWT chỉ chứa sub |

| 06/12 | Users, roles và gán/gỡ vai trò | 3.5 | 92ecfa2 / ae67762 | BR-02/03/04 và idempotent |

| 06/12 | Server và deterministic seed | 1.0 | 90bf636 | Dữ liệu thật và thứ tự sinh viên |

| 06/12 | Frontend React/Axios | 3.0 | 4a1bb1a | Đồng bộ UI theo quyền và lỗi từng trường |

| 06/12 | 68 test và Postman T01–T24 | 2.0 | 175ab9e / 071b8bb | Cô lập MongoDB và fixture độc lập |

| 07–08/12 | Deploy, kiểm thử online, bằng chứng | 4.0 | 7d8e6d4 / dad323b | Sửa export, Babel và fixture |

|  | Tổng thời gian | 17.0 |  | Theo nhật ký công việc |

3.2. Lịch sử commit

Dán kết quả lệnh dưới đây (tối thiểu 10 commit có nội dung, thông điệp commit viết rõ ràng):

git log --oneline --date=short --pretty=format:"%h %ad %s"

c1b045d docs: add deployment and verification guide
dad323b test: make Postman fixtures deterministic online
7d8e6d4 fix: export Express handler for Vercel runtime
b12a4f3 fix: place student first in seeded user list
33ca7c0 fix: pin Babel runtime for browser JSX
f677540 feat: configure Vercel and GitHub Pages deployment
071b8bb test: add Postman collection for T01-T24
175ab9e test: cover RBAC rules and API edge cases
90bf636 feat: wire Express server and deterministic seed
ae67762 feat: implement role and permission administration
92ecfa2 feat: implement user management and role assignment
f3bc699 feat: implement JWT authentication and profile
8cac9b1 feat: add RBAC data models and API utilities
4a1bb1a feat: build permission-aware React frontend
52b6829 chore: initialize RBAC assignment workspace

Repository chỉ có 1–2 commit lớn ở sát hạn nộp sẽ được giảng viên kiểm tra kỹ hơn khi vấn đáp.

3.3. Cấu trúc thư mục thực tế

Dán cây thư mục của repository (không gồm node_modules), ví dụ bằng lệnh tree -I node_modules hoặc tự gõ:

.github/workflows/pages.yml
backend/middleware/auth.js
backend/models/{Permission,Role,User}.js
backend/routes/{auth,users,roles,permissions}.js
backend/test/{auth,roles,users}.test.js, helpers.js
backend/utils/{http,rbac}.js
backend/{server,seed}.js, vercel.json, .env.example
frontend/index.html, README.md
postman/IT4409-RBAC.postman_collection.json
report/build_from_template.py, content.md, screenshots/S00.png…S19.png
package.json, README.md

4. Kiến trúc và thiết kế đã hiện thực

4.1. Sơ đồ triển khai

Tự vẽ (giấy, draw.io, Excalidraw…) sơ đồ gồm: trình duyệt, nơi chạy Frontend, nơi chạy Backend, MongoDB Atlas; ghi tên miền thật, giao thức, và chiều của request/response. Đánh dấu chỗ xảy ra preflight CORS.

Hình S00. Sơ đồ triển khai do bạn tự vẽ, có tên miền thật của bạn.

4.2. Khác biệt so với đề bài

Liệt kê mọi chỗ bạn làm khác đặc tả (tên trường, URI, mã lỗi, cấu trúc response, thư viện…). Nếu không có khác biệt, ghi "Không có".

| # | Đặc tả trong đề | Bạn đã làm | Lý do |

| 1 | Mật khẩu database mẫu bằng MSSV | Username MSSV, mật khẩu ngẫu nhiên mạnh; chỉ readWrite@it4409_rbac | Không đặt credential yếu khi Network Access mở cho Vercel |

| 2 | CDN và export serverless không quy định | Ghim Babel 7.28.4; default export function và giữ .app | Tránh automatic-runtime import và tương thích Vercel/test |

4.3. Bản đồ endpoint → mã nguồn

Mỗi endpoint ghi vị trí route handler (file:dòng) trong commit được chấm.

| Endpoint | Vị trí trong mã nguồn | Permission kiểm tra |

| POST /auth/tokens | backend/routes/auth.js:11–37 | công khai |

| GET /me | backend/routes/auth.js:39–43 | đã đăng nhập |

| GET /users | backend/routes/users.js:46–72 | users:read |

| POST /users | backend/routes/users.js:74–123 | users:create (+ roles:assign khi chọn role) |

| PATCH /users/:userId | backend/routes/users.js:130–162 | users:update |

| DELETE /users/:userId | backend/routes/users.js:164–174 | users:delete |

| PUT /users/:userId/roles/:roleId | backend/routes/users.js:182–189 | roles:assign |

| DELETE /users/:userId/roles/:roleId | backend/routes/users.js:191–202 | roles:assign |

| POST /roles | backend/routes/roles.js:67–94 | roles:create |

| PUT /roles/:roleId/permissions | backend/routes/roles.js:130–150 | roles:update |

| DELETE /roles/:roleId | backend/routes/roles.js:114–121 | roles:delete |

5. Triển khai online

5.1. Lựa chọn nền tảng

| Trả lời: / GitHub Pages phục vụ frontend tĩnh, Vercel chạy Express dưới dạng serverless và Atlas M0 lưu dữ liệu. Ba nền tảng có gói free, HTTPS và không cần quản trị VM. Vercel có thể cold start và có giới hạn invocation; Atlas M0 giới hạn 512 MB; Pages chỉ phục vụ nội dung tĩnh. Tôi cache promise kết nối MongoDB qua backend/server.js:26–46 để giảm số lần mở kết nối và chấp nhận độ trễ cold start của gói free. |

5.2. Biến môi trường trên host

Chỉ ghi tên và mục đích, tuyệt đối không ghi giá trị.

| Tên biến | Mục đích | Giá trị ở local khác ở host thế nào? |

| MONGODB_URI | Kết nối database | Local dùng MongoDB 127.0.0.1:27018; host dùng Atlas URI bí mật |

| JWT_SECRET | Ký và kiểm tra JWT | Giá trị ngẫu nhiên riêng, lưu .env và Vercel Secret |

| CORS_ORIGINS | Origin được phép | Host có https://loegaire.github.io; local có 127.0.0.1:5500 và localhost:5500 |

| […] | Thời hạn access token | 3600 giây ở cả hai |

5.3. Các bước triển khai

Ghi lại các bước bạn đã thực sự làm, đủ để một bạn khác làm lại được (build command, start command, cấu hình Network Access của MongoDB Atlas, cách Frontend biết URL Backend…).

| Trả lời: / 1) Tạo Atlas M0 AWS Singapore và user 202416617 chỉ có readWrite@it4409_rbac. 2) Thêm Network Access 0.0.0.0/0 cho IP động của Vercel. 3) Chạy npm run seed với MONGODB_URI trỏ Atlas, xác nhận 10 quyền, 5 role, 10 user. 4) Tạo Vercel project từ backend/, cấu hình bốn biến môi trường production và deploy backend/server.js bằng @vercel/node. 5) Đặt repository variable RBAC_API_BASE rồi chạy workflow Pages; workflow chỉ thay API base trong dist, không sửa component. 6) Đăng nhập bốn vai trò, kiểm tra CORS và chạy Newman production. |

Hình S01. Trang quản lý dịch vụ Backend trên host: trạng thái đang chạy, lần deploy gần nhất (thấy commit hash). Che các giá trị bí mật.

Hình S02. MongoDB Atlas: cấu hình Network Access và collection users (thấy passwordHash đã băm và roles là mảng ObjectId; che bớt hash).

5.4. Sự cố khi triển khai

Mô tả ít nhất một sự cố thật bạn gặp khi đưa lên host (chạy ở local được nhưng lên host thì lỗi).

| Hạng mục | Nội dung |

| Triệu chứng (thông báo lỗi nguyên văn) | ['FUNCTION_INVOCATION_FAILED; log: Invalid export found in module /var/task/server.js. The default export must be a function or server.'] |

| Cách bạn tìm nguyên nhân (log host, DevTools, Postman…) | ['Đọc Vercel function logs của request /api/v1/users và /auth/tokens'] |

| Nguyên nhân gốc | ['module.exports = { app } là object; @vercel/node yêu cầu default export là function/server'] |

| Cách sửa (commit hoặc thay đổi cấu hình) | ['Commit 7d8e6d48bf4401ffc85bd837c16b572cabc28771: module.exports = app; module.exports.app = app; deploy lại và kiểm tra 200/CORS'] |

5.5. Số liệu đo trên bản online

Đo bằng DevTools → tab Network (bật "Disable cache"). Ghi kết quả thật kèm thời điểm đo.

| Phép đo | Kết quả | Thời điểm đo |

| Request đầu tiên sau khi server không có truy cập > 15 phút (nếu host có cơ chế tự tắt) | 4.2 giây | 07/12/2026, lần chạy Newman đầu |

| POST /auth/tokens (server đang chạy) | 912 ms, 228 B | 08/12/2026 |

| GET /users?page=1&limit=10 – thời gian và kích thước response | 2.461 giây, 3.55 KB | 08/12/2026 |

| GET /users?page=1&limit=100 – thời gian và kích thước response | 1.390 giây, 3.55 KB | 08/12/2026 |

| Số request OPTIONS (preflight) khi mở trang Người dùng rồi khóa 1 người dùng | 3 request: GET users, GET roles, PATCH user | Kiểm tra trên production |

| Trả lời: / Hai phép đo limit có cùng kích thước vì database chỉ có 10 user nên limit=100 không trả thêm bản ghi; thời gian phụ thuộc mạng và serverless nên không dùng một lần đo để kết luận limit lớn nhanh hơn. Newman đo trung bình 1084 ms trên 43 request. OPTIONS xuất hiện vì frontend và API khác origin, Authorization và JSON/PATCH không thuộc simple request. |

6. Minh họa kết quả

Mỗi ảnh chụp trên bản online, thấy thanh địa chỉ. Dưới mỗi ảnh viết 1–2 câu mô tả điều ảnh chứng minh.

6.1. Xác thực

Hình S03. Màn hình đăng nhập hiển thị lỗi khi nhập sai mật khẩu, DevTools mở tab Network thấy request POST /auth/tokens trả 401.

Hình S04. Đăng nhập thành công bằng tài khoản của bạn (super-admin): header hiển thị họ tên, email, vai trò của bạn.

6.2. Hiển thị theo quyền

Hình S05. Cùng trang Người dùng khi đăng nhập bằng user-manager: không có nút Xóa, có nút Vai trò; dòng của chính người đó có nút Khóa bị vô hiệu.

Hình S06. Đăng nhập bằng member: chỉ có tab "Hồ sơ của tôi", danh sách quyền hiệu lực trống.

6.3. Quản lý người dùng

Hình S07. Danh sách người dùng có dữ liệu tối thiểu (bạn ở đầu danh sách, thành viên nhóm, các bạn xung quanh), đang lọc hoặc tìm kiếm, thấy thông tin phân trang.

Hình S08. Modal Thêm người dùng hiển thị lỗi validation dưới từng ô; và lỗi trùng email trả về từ server hiển thị dưới ô Email.

Hình S09. Modal Gán vai trò: vai trò vượt quyền bị vô hiệu kèm ghi chú; sau khi lưu, badge vai trò trong bảng được cập nhật.

6.4. Quản lý vai trò

Hình S10. Trang Vai trò: vai trò tự tạo của bạn, cột số quyền và số người dùng; modal sửa với checkbox quyền nhóm theo resource.

Hình S11. Thông báo lỗi khi xóa vai trò đang được gán (409 ROLE_IN_USE), DevTools thấy response body của lỗi.

6.5. Kỹ thuật

Hình S12. DevTools → Network: một request PATCH hoặc DELETE trên bản online, thấy request preflight OPTIONS và các header Access-Control-Allow-* trong response của nó.

Hình S13. DevTools → Network: chi tiết một request bất kỳ thấy header Authorization: Bearer … (che phần lớn token).

Hình S14. Giao diện trên màn hình điện thoại (thiết bị thật hoặc chế độ giả lập thiết bị của DevTools).

7. Kiểm thử

7.1. Kết quả Postman T01–T24 trên bản online

Chạy toàn bộ collection bằng "Collection Runner" với baseUrl là Backend online.

Hình S15. Kết quả Collection Runner: thấy URL của bản online, số test đạt/không đạt.

| # | Kỳ vọng (theo đề) | Kết quả thực tế (mã + error.code) | Đạt? |

| T01 | 401 UNAUTHENTICATED | 401 UNAUTHENTICATED | Đạt |

| T02 | 403 FORBIDDEN | 403 FORBIDDEN | Đạt |

| T03 | 200, meta đúng | 200; page=2, limit=3, totalPages=4 | Đạt |

| T04 | 200, chỉ bản ghi khớp | 200; q=nguyen, status=active | Đạt |

| T05 | 400 INVALID_QUERY_PARAMETER | 400 INVALID_QUERY_PARAMETER | Đạt |

| T06 | 201, có Location, không có passwordHash | 201 Created; Location; không hash | Đạt |

| T07 | 409 EMAIL_ALREADY_EXISTS | 409 EMAIL_ALREADY_EXISTS | Đạt |

| T08 | 400, WEAK_PASSWORD | 400 WEAK_PASSWORD | Đạt |

| T09 | 403 PRIVILEGE_ESCALATION | 403 PRIVILEGE_ESCALATION | Đạt |

| T10 | 200, các trường khác giữ nguyên | 200; chỉ phone thay đổi | Đạt |

| T11 | 400 FIELD_NOT_ALLOWED | 400 FIELD_NOT_ALLOWED | Đạt |

| T12 | 403 SELF_ACTION_FORBIDDEN | 403 SELF_ACTION_FORBIDDEN | Đạt |

| T13 | 204, 204, không trùng | 204 cả hai lần; auditor xuất hiện 1 lần | Đạt |

| T14 | 403 PRIVILEGE_ESCALATION | 403 PRIVILEGE_ESCALATION | Đạt |

| T15 | 403 ngay sau khi gỡ vai trò | 204 khi gỡ; token cũ nhận 403 FORBIDDEN | Đạt |

| T16 | 403 FORBIDDEN | 403 FORBIDDEN | Đạt |

| T17 | 204; GET → 404; đăng nhập → 401 | 204; GET 404; login 401 | Đạt |

| T18 | 404 USER_NOT_FOUND | 404 USER_NOT_FOUND | Đạt |

| T19 | 409 ROLE_CODE_EXISTS | 409 ROLE_CODE_EXISTS | Đạt |

| T20 | 409 SYSTEM_ROLE_PROTECTED | 409 SYSTEM_ROLE_PROTECTED | Đạt |

| T21 | 409 ROLE_IN_USE | 409 ROLE_IN_USE | Đạt |

| T22 | 400 PERMISSION_NOT_FOUND | 400 PERMISSION_NOT_FOUND | Đạt |

| T23 | 403 (header X-User-Role không có tác dụng) | 403 FORBIDDEN | Đạt |

| T24 | 400 MALFORMED_JSON | 400 MALFORMED_JSON | Đạt |

7.2. Các test chưa đạt

Với mỗi test chưa đạt: nguyên nhân bạn xác định được và hướng sửa. Nếu đạt hết, ghi "Đạt toàn bộ".

| Trả lời: / Đạt toàn bộ. Không còn test nào chưa đạt trong lần chạy cuối: 43 requests và 56 assertions đều pass. |

7.3. Kiểm thử bảo mật thủ công

Thực hiện trên bản online, đăng nhập bằng tài khoản member, mở DevTools → Console và gọi trực tiếp:

const token = sessionStorage.getItem("rbac_token"); // đổi theo cách bạn lưu token

const res = await fetch("<BACKEND_URL>/api/v1/users", {

method: "POST",

headers: { "Content-Type": "application/json", Authorization: `Bearer ${token}` },

body: JSON.stringify({ email: "hack@x.vn", fullName: "Hack", password: "Hack@2026", roleIds: [] }),

});

console.log(res.status, await res.json());

Hình S16. Console hiển thị kết quả lệnh trên.

| Trả lời: / Kết quả đúng mong đợi: member nhận 403 FORBIDDEN khi gọi POST /users trực tiếp. Ẩn nút chỉ nhằm cải thiện trải nghiệm; backend độc lập kiểm tra users:create nên không thể vượt quyền bằng DevTools hay Postman. |

8. Phân tích và giải thích

Mỗi câu yêu cầu dẫn chứng từ sản phẩm của bạn (file:dòng + permalink, commit hash, ảnh, số liệu thật). Câu trả lời đúng lý thuyết nhưng không có dẫn chứng tối đa được 1/3 số điểm của câu. Viết bằng lời của bạn, không cần dài.

Câu 1. Lần theo một request qua mã nguồn của bạn

Đăng nhập bằng user-manager và gán vai trò auditor cho một người dùng (bằng giao diện hoặc Postman). Liệt kê theo đúng thứ tự những hàm/middleware trong mã nguồn của bạn mà request PUT /users/:userId/roles/:roleId đi qua, từ lúc vào server tới lúc trả response:

| Thứ tự | Hàm / middleware | Vị trí (file:dòng) | Việc nó làm với request này |

| 1 | CORS, JSON, connectDatabase | server.js:15–46 | Kiểm tra origin, đọc JSON và mở/tái sử dụng kết nối Atlas |

| 2 | authenticate + requirePermission | middleware/auth.js:6–46 | jwt.verify(sub), populate roles, tạo req.permissions và kiểm tra roles:assign |

| 3 | loadUser + loadRole | routes/users.js:26–44 | Nạp target user chưa xóa và role auditor; trả 404 nếu không tồn tại |

| … | missingPermissions + $addToSet | routes/users.js:184–189 | Chặn leo thang rồi gán role idempotent và trả 204 |

Tạm thêm một dòng console.log in ra req.permissions ngay trước khi kiểm tra quyền, gọi lại request, chụp log (local hoặc log trên host), rồi xóa dòng log đó.

Hình S17. Log hiển thị nội dung req.permissions của user-manager.

| Trả lời: / Nếu thay auditor bằng super-admin, request dừng ở bước missingPermissions trước khi $addToSet. Backend trả 403 PRIVILEGE_ESCALATION vì user-manager không có đủ quyền của super-admin. Log S17 có sáu quyền: permissions:read, roles:assign, roles:read, users:create, users:read, users:update. Permalink: https://github.com/loegaire/it4409-rbac-202416617/blob/c1b045dbdf105457362bb9b264921b5ed3a869d9/backend/routes/users.js#L182-L189. |

Câu 2. Thí nghiệm "phá" code

Chọn một trong hai thí nghiệm, làm trên máy local, ghi kết quả rồi khôi phục code:

(a) Tạm xóa requirePermission("users:delete") khỏi route DELETE /users/:userId, dùng token user-manager xóa một người dùng.

(b) Tạm bỏ hàm thoát ký tự đặc biệt khi đưa q vào $regex, gọi GET /users?q=(((.

Hình S18. Kết quả request khi code bị "phá" và sau khi khôi phục.

| Trả lời: / Tôi tạm thay backend/routes/users.js:62 từ escapeRegex(String(q.q).trim()) thành String(q.q).trim(). Request q=((( làm MongoDB regex lỗi cú pháp và API trả 500 INTERNAL_ERROR. Khôi phục escapeRegex ở backend/utils/http.js:48, cùng request trả 200 với data rỗng và totalItems=0. Nếu không thoát, ký tự đặc biệt có thể gây lỗi truy vấn hoặc ReDoS. T04 chỉ thử q=nguyen và T05 thử limit nên collection chưa phát hiện case này; cần thêm test q=((( khẳng định 200. |

Câu 3. Đoạn mã khó nhất bạn đã viết

Dán đoạn mã (≤ 20 dòng) mà bạn mất nhiều thời gian nhất, kèm permalink.

pm.sendRequest({
  url: pm.variables.get("baseUrl") + "/users",
  method: "POST",
  header: { "Content-Type": "application/json", Authorization: "Bearer " + pm.collectionVariables.get("adminToken") },
  body: { mode: "raw", raw: JSON.stringify(fixture) }
}, (err, res) => {
  if (res.code === 201) pm.collectionVariables.set("victimUserId", res.json().id);
});

| Trả lời: / Dòng header là object map nên Authorization và Content-Type được gửi đúng; res.code là số nên assertion so sánh đúng. Bản đầu dùng array object không có key/value nên POST fixture trả 401, còn một số assertion dùng status nên so sánh sai. Newman hiển thị trực tiếp lỗi này. Commit sửa dad323b9dbe92fd92b7f85f6535bd5f533c6e199; sau đó 43 request/56 assertion đều pass. Permalink: https://github.com/loegaire/it4409-rbac-202416617/blob/c1b045dbdf105457362bb9b264921b5ed3a869d9/postman/IT4409-RBAC.postman_collection.json. |

Câu 4. 401 hay 403 trong code của bạn

| Trả lời: / 401: middleware/auth.js:9–24 (UNAUTHENTICATED, TOKEN_EXPIRED, INVALID_TOKEN) và routes/auth.js:26 (INVALID_CREDENTIALS). 403: routes/auth.js:27 (ACCOUNT_LOCKED), middleware/auth.js:36–42 (FORBIDDEN), routes/users.js:103,185,196 (PRIVILEGE_ESCALATION), routes/users.js:147,167,193 (SELF_ACTION_FORBIDDEN). Sai credential là 401; đúng credential nhưng tài khoản bị khóa là 403 vì danh tính đã xác định và trạng thái cấm đăng nhập. Frontend xử lý 401 tại frontend/index.html:297–301 bằng xóa token và phát auth:expired; 403 được giữ phiên và gọi reloadMe tại frontend/index.html:869–873. |

Câu 5. Thu hồi quyền có hiệu lực ngay

Trên bản online: mở hai trình duyệt (hoặc một cửa sổ ẩn danh). Cửa sổ A đăng nhập user-manager, cửa sổ B đăng nhập super-admin. B gỡ vai trò user-manager của A. A thao tác tiếp mà không đăng nhập lại.

Hình S19. Hai cửa sổ cạnh nhau: B vừa gỡ vai trò, A nhận lỗi ở thao tác kế tiếp (thấy mã lỗi trong Network).

| Trả lời: / backend/middleware/auth.js:21–29 nạp lại User.populate('roles') và tạo Set quyền ở mỗi request; JWT tại routes/auth.js:32–35 chỉ chứa sub. Nếu nhúng quyền vào JWT, token cũ vẫn giữ quyền đến khi hết hạn và vi phạm BR-07. Ở A, response 403 kích hoạt reloadMe tại frontend/index.html:872 nên tab/quyền được đồng bộ lại mà không cần đăng nhập lại. S19 ghi nhận 200 trước khi gỡ, 204 khi gỡ, 403 bằng token cũ và 200 sau khi gán lại. |

Câu 6. Một lỗi thật bạn đã gặp và sửa

Chọn lỗi khó nhất trong quá trình làm bài (không trùng với sự cố ở mục 5.4).

| Hạng mục | Nội dung |

| Triệu chứng (thông báo lỗi nguyên văn hoặc ảnh) | ["SyntaxError: Failed to execute 'appendChild' on 'Node': Cannot use import statement outside a module"] |

| Các giả thuyết bạn đã thử, theo thứ tự | ['Mock kiểm tra JSX thành công nên ban đầu nghi sai cú pháp; mở Chrome thật thấy Babel mới sinh automatic-runtime import'] |

| Công cụ dùng để chẩn đoán | ['Chrome Console và Network trên frontend thật, không chỉ jsdom'] |

| Nguyên nhân gốc | ['CDN @babel/standalone không ghim phiên bản dùng runtime mới không tương thích script thường'] |

| Commit sửa (hash + permalink) | ['33ca7c0dda71d36a55b1e5ee62bd23082d0bcb58 — ghim @babel/standalone@7.28.4 tại frontend/index.html:12'] |

| Điều bạn rút ra | ['Phải kiểm thử trên browser thật và ghim phiên bản CDN; mock không phát hiện khác biệt runtime'] |

Câu 7. Một quyết định thiết kế của bạn

Chọn một quyết định bạn đã cân nhắc giữa các phương án, ví dụ: lưu token ở sessionStorage hay localStorage; Frontend phục vụ chung với Backend hay tách riêng; gán vai trò bằng nhiều request song song hay tuần tự; phân trang offset hay cursor; lưu roles trong User hay dùng collection trung gian.

| Trả lời: / Tôi chọn sessionStorage thay localStorage tại frontend/index.html:259–261. sessionStorage giữ token qua reload trong cùng tab nhưng tự xóa khi đóng tab, giảm thời gian tồn tại nếu bị đánh cắp và tránh dùng chung giữa tabs. Đánh đổi là phải đăng nhập lại khi mở tab mới và token vẫn có thể bị đọc nếu có XSS. localStorage tiện hơn nhưng tồn tại lâu và chia sẻ giữa tabs. Với ứng dụng production lớn hơn, tôi sẽ dùng refresh cookie HttpOnly Secure SameSite và access token trong memory. |

Câu 8. CORS trên bản triển khai của bạn

| Trả lời: / Origin frontend thật là https://loegaire.github.io. CORS_ORIGINS production là https://loegaire.github.io,http://127.0.0.1:5500,http://localhost:5500; cấu hình tại backend/server.js:9–22. Preflight có access-control-allow-origin: https://loegaire.github.io; allow-methods: GET,POST,PUT,PATCH,DELETE; allow-headers: Authorization,Content-Type; expose-headers: Location; vary: Origin. Các header cho phép origin/method/header CRUD, cho frontend đọc Location và giúp cache phân biệt origin. Gọi từ https://example.com bị browser chặn vì origin không được phép; Postman vẫn gọi được vì CORS do browser thực thi chứ không phải cơ chế chặn CLI/server-to-server. |

Câu 9. Mở rộng yêu cầu (không cần viết code)

Giả sử có yêu cầu mới: "Mỗi khoa có quản lý riêng; quản lý khoa chỉ được xem, sửa, gán vai trò cho người dùng thuộc khoa mình."

| Trả lời: / Thêm facultyId bắt buộc cho User và collection Faculty nếu cần. Middleware nạp faculty của caller/target; GET /users thêm filter facultyId, còn GET/PATCH/DELETE, gán/gỡ role phải kiểm tra target cùng khoa. Super-admin toàn trường được bỏ scope; manager khoa chỉ được role có facultyScope tương ứng. Có thể thêm users:read:faculty, users:update:faculty, roles:assign:faculty hoặc dùng permission cũ kèm phạm vi khoa. BR-02 phải kiểm tra cả quyền và phạm vi, cấm chuyển facultyId hay tác động user khoa khác. Rủi ro là IDOR khi quên scope ở một endpoint, lộ dữ liệu khoa khác và leo thang qua role chung; cần test hai user cùng quyền nhưng khác khoa cho mọi endpoint. |

Câu 10. Hạn chế và hướng cải thiện

| Trả lời: / Thứ nhất, chỉ có access token một giờ và logout phía client; nếu có thêm một tuần tôi sẽ làm refresh token rotate/revoke bằng hash và cookie HttpOnly. Thứ hai, chưa có audit log nên chưa truy vết ai thay đổi role; tôi sẽ thêm collection AuditLog, ghi actor/action/target/time và trang lọc cho auditor. Thứ ba, offset pagination chậm và dễ trùng/sót khi dữ liệu lớn thay đổi liên tục; tôi sẽ chuyển cursor theo createdAt+_id và thêm index phù hợp. Ngoài ra CDN React/Axios/Babel có rủi ro chuỗi cung ứng nên cần bundle cục bộ/SRI, còn cold start free host có thể giảm bằng instance giữ ấm hoặc gói trả phí. |

9. Khai báo sử dụng AI

Liệt kê mọi lần sử dụng công cụ AI (ChatGPT, Claude, Gemini, Copilot…) có ảnh hưởng tới mã nguồn hoặc báo cáo. Nếu không sử dụng, ghi "Không sử dụng".

| # | Công cụ | Mục đích | Nội dung hỏi (tóm tắt) | AI trả lời / gợi ý gì | Bạn đã kiểm chứng, chỉnh sửa gì | File / commit liên quan |

| 1 | Kimi / Coding agent | Backend, RBAC và test (không bao gồm frontend/kiến trúc) | Models, routes, seed và business rules | Code theo đặc tả | Chạy 68 test, rà soát allow-list, JWT và BR-01–09 | 8cac9b1…90bf636, 175ab9e |

| 2 | Kimi / Coding agent | Triển khai và kiểm thử online | Vercel, Atlas, Pages, CORS, Newman | Cấu hình serverless và host | Sửa export, Babel và fixture; 56/56 assertion | f677540, 7d8e6d4, 33ca7c0, dad323b |

| 3 | Kimi / Coding agent | Bằng chứng và báo cáo | Log S17–S19, ảnh online, chỉnh mẫu DOCX | Cấu trúc báo cáo theo mẫu | Đối chiếu log, test, permalink; không dùng dữ liệu giả | c1b045d và commit báo cáo |

| Trả lời: / Phân chia trách nhiệm: Frontend và kiến trúc hệ thống do tôi (Tô Quang Thịnh) thiết kế và hiện thực. Coding agent hỗ trợ backend/test, triển khai, bằng chứng và báo cáo. Có gợi ý không phù hợp: Babel không ghim phiên bản gây lỗi browser dù mock pass; fixture Postman ban đầu sai schema header và status/code. Hai lỗi được phát hiện bằng Chrome/Newman thật và sửa trước khi nộp. |

10. Tự đánh giá và bài học

10.1. Tự chấm theo thang điểm của đề

| Tiêu chí | Điểm tối đa | Tự chấm | Căn cứ (dẫn tới mục/ảnh/test trong báo cáo) |

| Xác thực | 1.0 | 1.0 | T01, /me, S03–S04 |

| Người dùng | 2.0 | 2.0 | T03–T18, S07–S09 |

| RBAC Backend | 2.0 | 2.0 | 68 test, S17–S19 |

| Vai trò | 1.0 | 1.0 | T19–T22, S10–S11 |

| Chuẩn API | 1.0 | 1.0 | Error envelope, CORS, T23–T24, S12–S13 |

| Frontend | 2.0 | 2.0 | Đủ tabs/modals/interceptor, S04–S14 |

| Postman, dữ liệu, vấn đáp | 1.0 | 1.0 | 56/56 assertions và mục 8 |

| Cộng điểm (mở rộng, triển khai online) | +1.0 | +1.0 | Pages + Vercel + Atlas, S00–S02 |

| Tổng | 10 (+1) | 10 (+1) | Tự đánh giá theo bằng chứng hiện có |

10.2. Bài học

| Trả lời: / Thứ nhất, phân quyền phải nằm ở backend: S16 chứng minh member vẫn bị 403 khi gọi fetch trực tiếp dù UI ẩn nút. Thứ hai, JWT chỉ nên chứa danh tính nếu yêu cầu thu hồi ngay: S19 cho thấy populate role mỗi request làm token cũ mất quyền ngay. Thứ ba, mã lỗi và HTTP status phải nhất quán: 401/403 được xử lý khác nhau trong interceptor giúp UX rõ và tránh đăng xuất sai. Nếu làm lại, tôi sẽ viết test trình duyệt sớm hơn và chuẩn bị Postman fixture theo chiều request thật ngay từ đầu. |

Cam kết

Tôi cam kết báo cáo và mã nguồn nộp kèm là kết quả làm việc của cá nhân tôi; mọi sự hỗ trợ (từ bạn bè, tài liệu, công cụ AI) đã được khai báo đầy đủ ở mục 9. Tôi hiểu rằng giảng viên có thể kiểm tra lại bất kỳ nội dung nào trong báo cáo khi vấn đáp, và việc không giải thích được hoặc sao chép sẽ bị xử lý theo quy định của học phần.

Hà Nội, ngày 08 tháng 12 năm 2026

Sinh viên (ký và ghi rõ họ tên)

Tô Quang Thịnh