const { expect } = require("chai");
const {
  startDb,
  stopDb,
  resetDb,
  seedBase,
  makeUser,
  login,
  apiGet,
  apiSend,
  postJson,
  makeTokenDirect,
} = require("./helpers");
const User = require("../models/User");

describe("Auth & /me", function () {
  before(async function () {
    await startDb();
    await resetDb();
    await seedBase();
  });
  after(stopDb);

  let adminToken;

  before(async function () {
    adminToken = await login("admin@test.local", "Admin@2026").catch(async () => {
      const { email, password } = await makeUser({
        email: "admin@test.local",
        fullName: "Quản Trị Test",
        roleCodes: ["super-admin"],
      });
      return login(email, password);
    });
  });

  describe("POST /auth/tokens", function () {
    it("200: đăng nhập đúng, trả tokenType/accessToken/expiresIn, không trả passwordHash", async function () {
      const { email, password } = await makeUser({ roleCodes: ["member"] });
      const res = await postJson("/auth/tokens", { grantType: "password", email, password });
      expect(res.status).to.eq(200);
      expect(res.body.tokenType).to.eq("Bearer");
      expect(res.body.accessToken).to.be.a("string");
      expect(res.body.expiresIn).to.eq(3600);
      expect(JSON.stringify(res.body)).to.not.include("passwordHash");
    });

    it("cập nhật lastLoginAt sau khi đăng nhập", async function () {
      const { email, password } = await makeUser({ roleCodes: ["member"] });
      await postJson("/auth/tokens", { grantType: "password", email, password });
      const u = await User.findOne({ email });
      expect(u.lastLoginAt).to.be.a("date");
    });

    it("401 INVALID_CREDENTIALS: sai email và sai mật khẩu trả CÙNG một thông điệp", async function () {
      const wrongEmail = await postJson("/auth/tokens", {
        grantType: "password",
        email: "khong-ton-tai@test.local",
        password: "Whatever@1",
      });
      const { email, password } = await makeUser({ roleCodes: ["member"] });
      const wrongPassword = await postJson("/auth/tokens", {
        grantType: "password",
        email,
        password: "Sai@Matkhau1",
      });
      expect(wrongEmail.status).to.eq(401);
      expect(wrongPassword.status).to.eq(401);
      expect(wrongEmail.body.error.code).to.eq("INVALID_CREDENTIALS");
      expect(wrongEmail.body.error.message).to.eq(wrongPassword.body.error.message);
    });

    it("401: tài khoản deleted coi như không tồn tại", async function () {
      const { email, password } = await makeUser({ roleCodes: ["member"], status: "deleted" });
      const res = await postJson("/auth/tokens", { grantType: "password", email, password });
      expect(res.status).to.eq(401);
      expect(res.body.error.code).to.eq("INVALID_CREDENTIALS");
    });

    it("403 ACCOUNT_LOCKED: đúng thông tin nhưng bị khóa", async function () {
      const { email, password } = await makeUser({ roleCodes: ["member"], status: "locked" });
      const res = await postJson("/auth/tokens", { grantType: "password", email, password });
      expect(res.status).to.eq(403);
      expect(res.body.error.code).to.eq("ACCOUNT_LOCKED");
    });

    it("400 VALIDATION_ERROR: thiếu email/password, grantType khác 'password'", async function () {
      const missing = await postJson("/auth/tokens", { grantType: "password", email: "a@b.co" });
      expect(missing.status).to.eq(400);
      expect(missing.body.error.code).to.eq("VALIDATION_ERROR");
      expect(missing.body.error.details.map((d) => d.field)).to.include("password");

      const badGrant = await postJson("/auth/tokens", { grantType: "refresh", email: "a@b.co", password: "Whatever@1" });
      expect(badGrant.status).to.eq(400);
      expect(badGrant.body.error.details.map((d) => d.field)).to.include("grantType");
    });
  });

  describe("GET /me", function () {
    it("401 UNAUTHENTICATED khi thiếu header Authorization", async function () {
      const res = await apiGet("/me", null);
      expect(res.status).to.eq(401);
      expect(res.body.error.code).to.eq("UNAUTHENTICATED");
    });

    it("401 INVALID_TOKEN khi token sửa 1 ký tự", async function () {
      const token = await login((await makeUser({ roleCodes: ["member"] })).email, "Test@2026");
      const tampered = (token.slice(0, -3) + "xyz").slice(0, token.length);
      const res = await apiGet("/me", tampered);
      expect(res.status).to.eq(401);
      expect(res.body.error.code).to.eq("INVALID_TOKEN");
    });

    it("401 TOKEN_EXPIRED khi token hết hạn", async function () {
      const jwt = require("jsonwebtoken");
      const expired = jwt.sign({ sub: "000000000000000000000000" }, process.env.JWT_SECRET, { expiresIn: "-1s" });
      const res = await apiGet("/me", expired);
      expect(res.status).to.eq(401);
      expect(res.body.error.code).to.eq("TOKEN_EXPIRED");
    });

    it("401 khi token hợp lệ nhưng sub không tồn tại", async function () {
      const token = makeTokenDirect("000000000000000000000000");
      const res = await apiGet("/me", token);
      expect(res.status).to.eq(401);
    });

    it("401 khi người dùng bị khóa/xóa sau khi phát token (quyền tra lại từ CSDL)", async function () {
      const { user, email, password } = await makeUser({ roleCodes: ["member"] });
      const token = await login(email, password);
      user.status = "locked";
      await user.save();
      const res = await apiGet("/me", token);
      expect(res.status).to.eq(401);
    });

    it("200: hồ sơ + vai trò + permissions đã sắp xếp, không có passwordHash/_id/__v", async function () {
      const { email, password } = await makeUser({
        fullName: "Kiểm Toán Viên",
        roleCodes: ["auditor"],
      });
      const token = await login(email, password);
      const res = await apiGet("/me", token);
      expect(res.status).to.eq(200);
      const b = res.body;
      expect(b.email).to.eq(email);
      expect(b.roles.map((r) => r.code)).to.deep.eq(["auditor"]);
      expect(b.permissions).to.deep.eq([...b.permissions].sort());
      expect(b.permissions).to.include.members(["users:read", "roles:read", "permissions:read"]);
      expect(b.permissions).to.not.include("users:create");
      expect(b).to.not.have.property("passwordHash");
      expect(b).to.not.have.property("_id");
      expect(b).to.not.have.property("__v");
      expect(b).to.have.property("id");
      for (const r of b.roles) {
        expect(r).to.not.have.property("_id");
        expect(r).to.not.have.property("permissions");
      }
    });
  });

  describe("Lỗi chung", function () {
    it("404 ENDPOINT_NOT_FOUND dạng JSON cho URI không tồn tại", async function () {
      const res = await apiGet("/api/v1/khong-ton-tai", adminToken);
      expect(res.status).to.eq(404);
      expect(res.body.error.code).to.eq("ENDPOINT_NOT_FOUND");
      expect(res.headers["content-type"]).to.include("application/json");
    });

    it("400 MALFORMED_JSON khi body không phải JSON", async function () {
      const res = await apiSend("post", "/auth/tokens", null, undefined, '{"email": broken');
      expect(res.status).to.eq(400);
      expect(res.body.error.code).to.eq("MALFORMED_JSON");
    });
  });
});
