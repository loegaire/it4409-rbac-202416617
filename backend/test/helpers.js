// Hạ tầng test: MongoDB ảo (mongodb-memory-server) + app + tiện ích chung.
// KHÔNG bao giờ chạm database ngoài.
process.env.JWT_SECRET = process.env.JWT_SECRET || "test-secret-for-rbac-unit-and-integration";
process.env.ACCESS_TOKEN_TTL = "3600";

const { MongoMemoryServer } = require("mongodb-memory-server");
const mongoose = require("mongoose");
const bcrypt = require("bcryptjs");
const jwt = require("jsonwebtoken");
const { app } = require("../server");
const Permission = require("../models/Permission");
const Role = require("../models/Role");
const User = require("../models/User");

let mongod;

async function startDb() {
  mongod = await MongoMemoryServer.create();
  await mongoose.connect(mongod.getUri());
}

async function stopDb() {
  await mongoose.disconnect();
  if (mongod) await mongod.stop();
}

async function resetDb() {
  await Promise.all([Permission.deleteMany({}), Role.deleteMany({}), User.deleteMany({})]);
}

// Seed tối giản: 4 vai trò hệ thống đúng ma trận quyền + 1 vai trò tùy chỉnh
async function seedBase() {
  const PERMISSIONS = [
    ["users:read", "users", "read"],
    ["users:create", "users", "create"],
    ["users:update", "users", "update"],
    ["users:delete", "users", "delete"],
    ["roles:read", "roles", "read"],
    ["roles:create", "roles", "create"],
    ["roles:update", "roles", "update"],
    ["roles:delete", "roles", "delete"],
    ["roles:assign", "roles", "assign"],
    ["permissions:read", "permissions", "read"],
  ].map(([code, resource, action]) => ({ code, resource, action, description: code }));

  const perms = await Permission.insertMany(PERMISSIONS);
  const ALL = perms.map((p) => p.code);

  const roles = await Role.insertMany([
    { code: "super-admin", name: "Quản trị viên tối cao", isSystem: true, permissions: ALL },
    { code: "user-manager", name: "Quản lý người dùng", isSystem: true, permissions: ["users:read", "users:create", "users:update", "roles:read", "roles:assign", "permissions:read"] },
    { code: "auditor", name: "Kiểm toán viên", isSystem: true, permissions: ["users:read", "roles:read", "permissions:read"] },
    { code: "member", name: "Thành viên", isSystem: true, permissions: [] },
    { code: "tro-giang", name: "Trợ giảng", isSystem: false, permissions: ["users:read", "roles:read"], description: "Vai trò tùy chỉnh" },
  ]);
  return Object.fromEntries(roles.map((r) => [r.code, r]));
}

// Tạo user + token Bearer cho vai trò (mảng mã role)
async function makeUser(overrides = {}) {
  const {
    email = `u${Date.now()}${Math.floor(Math.random() * 1e6)}@test.local`,
    fullName = "Người Dùng Test",
    password = "Test@2026",
    roleCodes = ["member"],
    status = "active",
  } = overrides;
  const roleDocs = await Role.find({ code: { $in: roleCodes } });
  const user = await User.create({
    email,
    fullName,
    phone: null,
    passwordHash: await bcrypt.hash(password, 4),
    status,
    roles: roleDocs.map((r) => r._id),
  });
  return { user, email, password };
}

async function login(email, password) {
  const res = await postJson("/api/v1/auth/tokens", { grantType: "password", email, password });
  if (res.status !== 200) throw new Error(`login failed for ${email}: ${JSON.stringify(res.body)}`);
  return res.body.accessToken;
}

async function tokenFor(roleCodes, overrides = {}) {
  const { email, password } = await makeUser({ roleCodes, ...overrides });
  return login(email, password);
}

function bearer(token) {
  return { Authorization: `Bearer ${token}` };
}

// Gọi API qua Express app (không cần mạng)
const request = require("supertest");

// Mọi URL test viết ngắn ("/users") tự động thành "/api/v1/users"
const P = (u) => (u.startsWith("/api/v1") ? u : `/api/v1${u}`);

function postJson(url, body) {
  return request(app).post(P(url)).set("Content-Type", "application/json").send(body);
}

function apiGet(url, token) {
  const r = request(app).get(P(url));
  return token ? r.set(bearer(token)) : r;
}

function apiSend(method, url, token, body, rawBody) {
  const r = request(app)[method](P(url));
  if (token) r.set(bearer(token));
  if (rawBody !== undefined) {
    r.set("Content-Type", "application/json");
    r.send(rawBody);
  } else if (body !== undefined) {
    r.send(body);
  }
  return r;
}

function makeTokenDirect(userId) {
  return jwt.sign({ sub: String(userId) }, process.env.JWT_SECRET, { expiresIn: 3600 });
}

module.exports = {
  app,
  startDb,
  stopDb,
  resetDb,
  seedBase,
  makeUser,
  login,
  tokenFor,
  bearer,
  apiGet,
  apiSend,
  postJson,
  makeTokenDirect,
};
