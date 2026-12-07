require("dotenv").config();
const mongoose = require("mongoose");
const bcrypt = require("bcryptjs");
const Role = require("./models/Role");
const User = require("./models/User");
const Permission = require("./models/Permission");

const PERMISSIONS = [
  ["users:read", "Xem danh sách và chi tiết người dùng"],
  ["users:create", "Tạo người dùng"],
  ["users:update", "Sửa thông tin, khóa/mở khóa người dùng"],
  ["users:delete", "Xóa người dùng"],
  ["roles:read", "Xem role và quyền của role"],
  ["roles:create", "Tạo role"],
  ["roles:update", "Sửa role, thay bộ quyền của role"],
  ["roles:delete", "Xóa role"],
  ["roles:assign", "Gán / gỡ role cho người dùng"],
  ["permissions:read", "Xem danh mục quyền"],
].map(([code, description]) => ({ code, resource: code.split(":")[0], action: code.split(":")[1], description }));

// Ma trận quyền mục II.1.5
const ALL = PERMISSIONS.map((p) => p.code);
const ROLES = [
  { code: "super-admin", name: "Quản trị viên tối cao", isSystem: true, permissions: ALL },
  { code: "user-manager", name: "Quản lý người dùng", isSystem: true, permissions: ["users:read", "users:create", "users:update", "roles:read", "roles:assign", "permissions:read"] },
  { code: "auditor", name: "Kiểm toán viên", isSystem: true, permissions: ["users:read", "roles:read", "permissions:read"] },
  { code: "member", name: "Thành viên", isSystem: true, permissions: [] },
];

// Dữ liệu thật theo yêu cầu "Dữ liệu tối thiểu" (mục I.11): sinh viên + giảng viên demo
const USERS = [
  { email: "202416617@sis.hust.edu.vn", fullName: "Tô Quang Thịnh", phone: "+84901112233", password: "Admin@2026", roles: ["super-admin"] },
  { email: "20235354@sis.hust.edu.vn", fullName: "Vũ Đăng Khoa", phone: null, password: "Manager@2026", roles: ["user-manager"] },
  { email: "202416567@sis.hust.edu.vn", fullName: "Nguyễn Đăng Minh", phone: null, password: "Auditor@2026", roles: ["auditor"] },
  { email: "202416637@sis.hust.edu.vn", fullName: "Phạm Anh Tuấn", phone: null, password: "Member@2026", roles: ["member"] },
  { email: "20239755@sis.hust.edu.vn", fullName: "Nguyễn Vũ Duy Anh", phone: null, password: "Member@2026", roles: ["member", "tro-giang"] },
  { email: "20235448@sis.hust.edu.vn", fullName: "Phạm Phú Trường", phone: null, password: "Member@2026", roles: ["member"] },
  // Tài khoản giảng viên demo cho từng vai trò hệ thống
  { email: "gv.admin@rbac.local", fullName: "Giảng viên Quản trị (demo)", phone: null, password: "Lecturer@2026", roles: ["super-admin"] },
  { email: "gv.manager@rbac.local", fullName: "Giảng viên Quản lý (demo)", phone: null, password: "Lecturer@2026", roles: ["user-manager"] },
  { email: "gv.auditor@rbac.local", fullName: "Giảng viên Kiểm toán (demo)", phone: null, password: "Lecturer@2026", roles: ["auditor"] },
  { email: "gv.member@rbac.local", fullName: "Giảng viên Thành viên (demo)", phone: null, password: "Lecturer@2026", roles: ["member"] },
];

(async () => {
  await mongoose.connect(process.env.MONGODB_URI);

  await Promise.all([Permission.deleteMany({}), Role.deleteMany({}), User.deleteMany({})]);

  await Permission.insertMany(PERMISSIONS);

  // Vai trò hệ thống + 1 vai trò tự tạo (tro-giang) gán cho ít nhất 1 người
  const roles = await Role.insertMany([
    ...ROLES,
    { code: "tro-giang", name: "Trợ giảng", isSystem: false, permissions: ["users:read", "roles:read"], description: "Hỗ trợ xem danh sách người dùng" },
  ]);
  const roleId = Object.fromEntries(roles.map((r) => [r.code, r._id]));

  await Promise.all([Permission.init(), Role.init(), User.init()]); // tạo unique index

  const createdBase = Date.now();
  for (const [index, u] of USERS.entries()) {
    await User.create({
      email: u.email,
      fullName: u.fullName,
      phone: u.phone ?? null,
      passwordHash: await bcrypt.hash(u.password, 10),
      roles: u.roles.map((code) => roleId[code]),
      // Sinh viên đứng đầu danh sách mặc định -createdAt; các bản ghi sau giảm dần 1 giây.
      createdAt: new Date(createdBase - index * 1000),
    });
  }

  console.log(`Đã tạo ${PERMISSIONS.length} quyền, ${roles.length} role, ${USERS.length} người dùng.`);
  await mongoose.disconnect();
})().catch((err) => {
  console.error("Seed Error:", err.message);
  process.exit(1);
});
