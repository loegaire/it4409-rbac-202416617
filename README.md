# IT4409 — Fullstack RBAC

**Sinh viên:** Tô Quang Thịnh — **MSSV:** 202416617  
Ứng dụng quản lý người dùng và phân quyền theo vai trò, xây dựng theo đúng đặc tả Ex3 Fullstack RBAC.

## Kết quả online

- **Frontend:** https://loegaire.github.io/it4409-rbac-202416617/
- **Backend:** https://it4409-rbac-202416617-api.vercel.app/api/v1
- **Repository:** https://github.com/loegaire/it4409-rbac-202416617
- **Postman:** [`postman/IT4409-RBAC.postman_collection.json`](postman/IT4409-RBAC.postman_collection.json)
- **Báo cáo PDF:** [`report/202416617_ToQuangThinh_Ex4_RBAC.pdf`](report/202416617_ToQuangThinh_Ex4_RBAC.pdf) — 36 trang, chỉnh trực tiếp từ mẫu giảng viên
- **Báo cáo trên Drive:** https://drive.google.com/file/d/1JYPLLp4LVgWXrJdK_MNOHznm9M4jZkJs/view?usp=sharing

## Kiến trúc

- **Backend:** Node.js, Express 5, Mongoose 8, MongoDB Atlas M0 (AWS Singapore), JWT Bearer.
- **Frontend:** React 18 CDN, Babel 7, Axios, HTML/CSS; token trong `sessionStorage`.
- **Hosting:** GitHub Pages → Vercel serverless function → MongoDB Atlas.
- **RBAC:** User n:n Role n:n Permission; JWT chỉ chứa `sub`, quyền được truy vấn lại từ MongoDB ở mọi request.

## Tài khoản kiểm tra online

| Vai trò | Email | Mật khẩu |
|---|---|---|
| super-admin | `gv.admin@rbac.local` | `Lecturer@2026` |
| user-manager | `gv.manager@rbac.local` | `Lecturer@2026` |
| auditor | `gv.auditor@rbac.local` | `Lecturer@2026` |
| member | `gv.member@rbac.local` | `Lecturer@2026` |
| super-admin (sinh viên) | `202416617@sis.hust.edu.vn` | `Admin@2026` |

Đây là tài khoản demo cho giảng viên, không phải mật khẩu cá nhân. Không xóa, khóa hoặc đổi mật khẩu bốn tài khoản `gv.*` trong thời gian chấm.

## Chạy local

Yêu cầu Node.js 22+ và một MongoDB URI.

```bash
cd backend
cp .env.example .env
# Sửa MONGODB_URI, JWT_SECRET và CORS_ORIGINS trong .env
npm install
npm run seed
npm start
```

Mở frontend ở origin khác để kiểm tra CORS:

```bash
cd frontend
python3 -m http.server 5500
# http://127.0.0.1:5500
```

Mặc định frontend gọi `http://localhost:3001/api/v1`. Có thể đặt `window.RBAC_API_BASE` trước script ứng dụng để đổi backend mà không sửa component.

## Kiểm thử

```bash
# Toàn bộ test tích hợp dùng MongoDB tạm, không chạm Atlas
npm test
# hoặc npm run check: thêm kiểm tra cú pháp server.js
```

Kết quả đã kiểm chứng: **68/68 test passing**.

Chạy Postman T01–T24 bằng Newman:

```bash
# Collection thay đổi dữ liệu; seed trước khi chạy và seed lại sau khi chạy.
npm run seed
npx newman run postman/IT4409-RBAC.postman_collection.json \
  --env-var "baseUrl=https://it4409-rbac-202416617-api.vercel.app/api/v1"
npm run seed
```

Kết quả trên production: **43 requests, 56 assertions, 0 failed**. Collection có hai request T13 để chứng minh gán vai trò idempotent và cleanup các fixture tạm.

## API chính

| Nhóm | Endpoint |
|---|---|
| Xác thực | `POST /auth/tokens`, `GET /me` |
| Người dùng | `GET/POST /users`, `GET/PATCH/DELETE /users/:userId` |
| Vai trò của user | `GET /users/:userId/roles`, `PUT/DELETE /users/:userId/roles/:roleId` |
| Vai trò | `GET/POST /roles`, `GET/PATCH/DELETE /roles/:roleId` |
| Quyền của role | `GET/PUT /roles/:roleId/permissions` |
| Danh mục quyền | `GET /permissions` |

Danh sách người dùng hỗ trợ `q`, `status`, `roleId`, `sort`, `page`, `limit`. Mọi lỗi có cùng dạng `{ "error": { "code", "message", "details?" } }`; không response nào trả `passwordHash`.

## Biến môi trường

| Biến | Mục đích |
|---|---|
| `MONGODB_URI` | Kết nối database `it4409_rbac`; chỉ lưu trong `.env`/Vercel Secret |
| `JWT_SECRET` | Khóa ký JWT ngẫu nhiên dài; chỉ lưu trong `.env`/Vercel Secret |
| `ACCESS_TOKEN_TTL` | Thời hạn access token, mặc định 3600 giây |
| `CORS_ORIGINS` | Danh sách origin được phép, phân tách bằng dấu phẩy |
| `PORT` | Cổng local, mặc định 3001 |
| `RBAC_API_BASE` | Repository variable để GitHub Actions ghi URL API vào bản Pages |

Không commit `.env`, `.env.local`, token, mật khẩu database hoặc `node_modules`.

## Cấu trúc

```text
.
├── .github/workflows/pages.yml
├── backend/
│   ├── middleware/auth.js
│   ├── models/{Permission,Role,User}.js
│   ├── routes/{auth,users,roles,permissions}.js
│   ├── test/
│   ├── utils/{http,rbac}.js
│   ├── seed.js
│   ├── server.js
│   └── vercel.json
├── frontend/
│   ├── index.html
│   └── README.md
├── postman/IT4409-RBAC.postman_collection.json
├── package.json
└── README.md
```

## Ghi chú triển khai

- `backend/server.js` export Express function cho Vercel và giữ `.app` cho test.
- Serverless function mở kết nối MongoDB ở request đầu tiên và cache promise cho các request sau.
- Atlas user `202416617` chỉ có `readWrite@it4409_rbac`; mật khẩu ngẫu nhiên không nằm trong repo.
- Network Access `0.0.0.0/0` cần cho IP động của Vercel; an toàn phụ thuộc vào credential mạnh và quyền database tối thiểu.
- GitHub Actions chỉ thay chuỗi API base trong artifact Pages; mã component không đổi giữa local và production.
