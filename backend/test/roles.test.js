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
} = require("./helpers");
const Role = require("../models/Role");
const User = require("../models/User");

describe("Roles & Permissions API", function () {
  before(startDb);
  after(stopDb);

  let roles;
  let adminToken; // super-admin
  let managerToken; // user-manager
  let memberToken;
  let auditorToken; // auditor: có roles:read/permissions:read, KHÔNG có users:delete

  beforeEach(async function () {
    await resetDb();
    roles = await seedBase();
    const admin = await makeUser({ email: "admin@t.local", fullName: "Quản Trị", roleCodes: ["super-admin"] });
    const manager = await makeUser({ email: "manager@t.local", fullName: "Quản Lý", roleCodes: ["user-manager"] });
    const member = await makeUser({ email: "member@t.local", fullName: "Thành Viên", roleCodes: ["member"] });
    const auditor = await makeUser({ email: "auditor@t.local", fullName: "Kiểm Toán", roleCodes: ["auditor"] });
    adminToken = await login(admin.email, admin.password);
    managerToken = await login(manager.email, manager.password);
    memberToken = await login(member.email, member.password);
    auditorToken = await login(auditor.email, auditor.password);
  });

  describe("GET /roles", function () {
    it("200: danh sách có userCount đúng; manager (roles:read) xem được, member thì không", async function () {
      const forbidden = await apiGet("/roles?limit=100", memberToken); // member không có roles:read
      expect(forbidden.status).to.eq(403);
      const res = await apiGet("/roles?limit=100", managerToken);
      expect(res.status).to.eq(200);
      const byCode = Object.fromEntries(res.body.data.map((r) => [r.code, r]));
      expect(byCode["member"].userCount).to.eq(1);
      expect(byCode["user-manager"].userCount).to.eq(1);
      expect(byCode["auditor"].userCount).to.eq(1);
      expect(byCode["tro-giang"].isSystem).to.eq(false);
      expect(byCode["tro-giang"].userCount).to.eq(0); // chưa ai mang vai trò này
      expect(byCode["tro-giang"].permissions).to.have.members(["users:read", "roles:read"]);
      const view = res.body.data[0];
      expect(Object.keys(view).sort()).to.deep.eq(
        ["id", "code", "name", "description", "isSystem", "permissions", "userCount", "createdAt", "updatedAt"].sort(),
      );
    });

    it("400 INVALID_QUERY_PARAMETER cho sort=userCount và q 1 ký tự", async function () {
      const badSort = await apiGet("/roles?sort=userCount", adminToken);
      expect(badSort.status).to.eq(400);
      expect(badSort.body.error.details[0].field).to.eq("sort");

      const badQ = await apiGet("/roles?q=a", adminToken);
      expect(badQ.status).to.eq(400);
      expect(badQ.body.error.details[0].field).to.eq("q");
    });

    it("200: q tìm theo name/code; 401 khi không có token", async function () {
      const res = await apiGet("/roles?q=gia", adminToken);
      expect(res.status).to.eq(200);
      expect(res.body.data.map((r) => r.code)).to.deep.eq(["tro-giang"]);

      const noAuth = await apiGet("/roles", null);
      expect(noAuth.status).to.eq(401);
    });
  });

  describe("POST /roles", function () {
    it("201: tạo vai trò mới, Location header", async function () {
      const res = await apiSend("post", "/roles", adminToken, {
        code: "mon-hoc",
        name: "Quản lý môn học",
        description: "Vai trò demo",
        permissions: ["users:read"],
      });
      expect(res.status).to.eq(201);
      expect(res.headers.location).to.match(/\/roles\/[a-f0-9]{24}$/i);
      expect(res.body.isSystem).to.eq(false);
      expect(res.body.permissions).to.deep.eq(["users:read"]);
    });

    it("T19: mã trùng -> 409 ROLE_CODE_EXISTS", async function () {
      const res = await apiSend("post", "/roles", adminToken, { code: "member", name: "Trùng mã" });
      expect(res.status).to.eq(409);
      expect(res.body.error.code).to.eq("ROLE_CODE_EXISTS");
    });

    it("400 VALIDATION_ERROR: sai code regex, name quá ngắn, trường lạ", async function () {
      const badCode = await apiSend("post", "/roles", adminToken, { code: "Bad_Code", name: "Tên hợp lệ" });
      expect(badCode.status).to.eq(400);
      expect(badCode.body.error.details.map((d) => d.field)).to.include("code");

      const shortName = await apiSend("post", "/roles", adminToken, { code: "hop-le", name: "A" });
      expect(shortName.status).to.eq(400);

      const extra = await apiSend("post", "/roles", adminToken, { code: "hop-le-2", name: "Tên hợp lệ", isSystem: true });
      expect(extra.status).to.eq(400);
      expect(extra.body.error.details[0].issue).to.eq("FIELD_NOT_ALLOWED");
    });

    it("T22: quyền không tồn tại -> 400 PERMISSION_NOT_FOUND; vượt quyền -> 403 PRIVILEGE_ESCALATION", async function () {
      const ghost = await apiSend("post", "/roles", adminToken, {
        code: "ghost-perm",
        name: "Quyền Ma",
        permissions: ["users:fly"],
      });
      expect(ghost.status).to.eq(400);
      expect(ghost.body.error.code).to.eq("PERMISSION_NOT_FOUND");
      expect(ghost.body.error.details[0].field).to.eq("permissions");

      // auditor có roles:create? không — dùng caller có roles:create nhưng thiếu users:delete:
      // gán thêm roles:create cho auditor trong CSDL để mô phỏng "người tạo vai trò có quyền hạn chế"
      const auditorDoc = await User.findOne({ email: "auditor@t.local" });
      const rcRole = await Role.create({ code: "tao-vai-tro", name: "Người Tạo Vai Trò", permissions: ["roles:create", "users:read", "roles:read"] });
      await User.updateOne({ _id: auditorDoc._id }, { $addToSet: { roles: rcRole._id } });
      const auditorCanCreate = await login("auditor@t.local", "Test@2026");

      const esc = await apiSend("post", "/roles", auditorCanCreate, {
        code: "qua-quyen",
        name: "Vượt quyền",
        permissions: ["users:delete", "roles:read"],
      });
      expect(esc.status).to.eq(403);
      expect(esc.body.error.code).to.eq("PRIVILEGE_ESCALATION");

      const okSubset = await apiSend("post", "/roles", auditorCanCreate, {
        code: "trong-quyen",
        name: "Trong quyền",
        permissions: ["users:read", "roles:read"],
      });
      expect(okSubset.status).to.eq(201);
    });

    it("403 FORBIDDEN khi không có roles:create", async function () {
      const res = await apiSend("post", "/roles", memberToken, { code: "khong-duoc", name: "Không được" });
      expect(res.status).to.eq(403);
      expect(res.body.error.code).to.eq("FORBIDDEN");
    });
  });

  describe("GET/PATCH/DELETE /roles/:roleId", function () {
    let custom;

    beforeEach(async function () {
      custom = (await apiSend("post", "/roles", adminToken, {
        code: "tam-thoi",
        name: "Vai Trò Tạm",
        description: "Sẽ xóa",
        permissions: ["users:read"],
      })).body;
    });

    it("200 GET chi tiết; 404 ROLE_NOT_FOUND cho id sai và không tồn tại", async function () {
      const ok = await apiGet(`/roles/${custom.id}`, adminToken);
      expect(ok.status).to.eq(200);
      expect(ok.body.userCount).to.eq(0);

      const bad = await apiGet("/roles/abc", adminToken);
      expect(bad.status).to.eq(404);
      expect(bad.body.error.code).to.eq("ROLE_NOT_FOUND");

      const missing = await apiGet(`/roles/${"0".repeat(24)}`, adminToken);
      expect(missing.status).to.eq(404);
    });

    it("PATCH: chỉ name/description; code/isSystem/permissions -> 400 FIELD_NOT_ALLOWED", async function () {
      const ok = await apiSend("patch", `/roles/${custom.id}`, adminToken, { name: "Tên Mới", description: "Mô tả mới" });
      expect(ok.status).to.eq(200);
      expect(ok.body.name).to.eq("Tên Mới");
      expect(ok.body.code).to.eq("tam-thoi"); // code không đổi

      const bad = await apiSend("patch", `/roles/${custom.id}`, adminToken, { code: "khong-doi-duoc" });
      expect(bad.status).to.eq(400);
      expect(bad.body.error.details[0].issue).to.eq("FIELD_NOT_ALLOWED");
    });

    it("T20/T21: DELETE role hệ thống -> 409 SYSTEM_ROLE_PROTECTED; role đang dùng -> 409 ROLE_IN_USE; xóa rỗng -> 204", async function () {
      const sys = await apiSend("delete", `/roles/${roles.member._id}`, adminToken);
      expect(sys.status).to.eq(409);
      expect(sys.body.error.code).to.eq("SYSTEM_ROLE_PROTECTED");

      // member là role hệ thống -> SYSTEM_ROLE_PROTECTED; dùng role tùy chỉnh đang được gán cho ROLE_IN_USE
      const assigned = await Role.create({ code: "dang-dung", name: "Vai Trò Đang Dùng", permissions: ["users:read"] });
      const holder = (await makeUser({ email: "holder-role@t.local", fullName: "Người Giữ", roleCodes: ["member"] })).user;
      await User.updateOne({ _id: holder._id }, { $addToSet: { roles: assigned._id } });
      const inUse = await apiSend("delete", `/roles/${assigned._id}`, adminToken);
      expect(inUse.status).to.eq(409);
      expect(inUse.body.error.code).to.eq("ROLE_IN_USE");

      const ok = await apiSend("delete", `/roles/${custom.id}`, adminToken);
      expect(ok.status).to.eq(204);
      const gone = await apiGet(`/roles/${custom.id}`, adminToken);
      expect(gone.status).to.eq(404);
    });

    it("403 FORBIDDEN khi không có roles:delete", async function () {
      const res = await apiSend("delete", `/roles/${custom.id}`, managerToken);
      expect(res.status).to.eq(403);
      expect(res.body.error.code).to.eq("FORBIDDEN");
    });
  });

  describe("Quyền của vai trò", function () {
    let custom;

    beforeEach(async function () {
      custom = (await apiSend("post", "/roles", adminToken, {
        code: "doi-quyen",
        name: "Vai Trò Đổi Quyền",
        permissions: ["users:read"],
      })).body;
    });

    it("RP1: GET /roles/:id/permissions trả đầy đủ resource/action/description", async function () {
      const res = await apiGet(`/roles/${custom.id}/permissions`, adminToken);
      expect(res.status).to.eq(200);
      expect(res.body.meta).to.deep.eq({ totalItems: 1 });
      expect(res.body.data[0]).to.deep.eq({
        code: "users:read",
        resource: "users",
        action: "read",
        description: "users:read",
      });
    });

    it("RP2: PUT thay toàn bộ bộ quyền -> 200, body là role sau cập nhật", async function () {
      const res = await apiSend("put", `/roles/${custom.id}/permissions`, adminToken, {
        permissions: ["users:read", "users:create", "roles:read"],
      });
      expect(res.status).to.eq(200);
      expect(res.body.permissions.sort()).to.deep.eq(["roles:read", "users:create", "users:read"].sort());
      const doc = await Role.findById(custom.id);
      expect(doc.permissions).to.include.members(["users:create", "roles:read"]);
    });

    it("T20: PUT permissions lên role hệ thống -> 409 SYSTEM_ROLE_PROTECTED", async function () {
      const res = await apiSend("put", `/roles/${roles.member._id}/permissions`, adminToken, {
        permissions: ["users:read"],
      });
      expect(res.status).to.eq(409);
      expect(res.body.error.code).to.eq("SYSTEM_ROLE_PROTECTED");
    });

    it("T22: PUT permissions chứa 'users:fly' -> 400 PERMISSION_NOT_FOUND", async function () {
      const res = await apiSend("put", `/roles/${custom.id}/permissions`, adminToken, {
        permissions: ["users:read", "users:fly"],
      });
      expect(res.status).to.eq(400);
      expect(res.body.error.code).to.eq("PERMISSION_NOT_FOUND");
      expect(res.body.error.details[0].field).to.eq("permissions");
    });

    it("BR-02: thay bộ quyền không được thêm/bớt quyền ngoài quyền của người gọi", async function () {
      // caller: người có roles:update nhưng thiếu users:delete
      const auditorDoc = await User.findOne({ email: "auditor@t.local" });
      const ruRole = await Role.create({ code: "sua-vai-tro", name: "Người Sửa Vai Trò", permissions: ["roles:update", "users:read", "roles:read"] });
      await User.updateOne({ _id: auditorDoc._id }, { $addToSet: { roles: ruRole._id } });
      const updater = await login("auditor@t.local", "Test@2026");

      // thêm users:delete (updater không có) -> 403
      const add = await apiSend("put", `/roles/${custom.id}/permissions`, updater, {
        permissions: ["users:read", "users:delete"],
      });
      expect(add.status).to.eq(403);
      expect(add.body.error.code).to.eq("PRIVILEGE_ESCALATION");

      // bớt users:read (updater có) và thêm roles:delete (không có) -> 403
      const mix = await apiSend("put", `/roles/${custom.id}/permissions`, updater, {
        permissions: ["roles:delete"],
      });
      expect(mix.status).to.eq(403);

      // chỉ thao tác với quyền mình có -> 200
      const ok = await apiSend("put", `/roles/${custom.id}/permissions`, updater, {
        permissions: ["users:read", "roles:read"],
      });
      expect(ok.status).to.eq(200);
    });

    it("400 khi thiếu permissions / sai kiểu", async function () {
      const missing = await apiSend("put", `/roles/${custom.id}/permissions`, adminToken, {});
      expect(missing.status).to.eq(400);
      expect(missing.body.error.details[0].field).to.eq("permissions");

      const wrongType = await apiSend("put", `/roles/${custom.id}/permissions`, adminToken, { permissions: "users:read" });
      expect(wrongType.status).to.eq(400);
    });
  });

  describe("GET /permissions", function () {
    it("200: danh mục cố định, sắp theo resource, code; lọc resource", async function () {
      const all = await apiGet("/permissions", managerToken);
      expect(all.status).to.eq(200);
      expect(all.body.data).to.have.lengthOf(10);
      const sorted = [...all.body.data].sort(
        (a, b) => a.resource.localeCompare(b.resource) || a.code.localeCompare(b.code),
      );
      expect(all.body.data.map((p) => p.code)).to.deep.eq(sorted.map((p) => p.code));

      const usersOnly = await apiGet("/permissions?resource=users", managerToken);
      expect(usersOnly.status).to.eq(200);
      expect(usersOnly.body.data.map((p) => p.code)).to.deep.eq([
        "users:create",
        "users:delete",
        "users:read",
        "users:update",
      ]);
    });

    it("401 khi chưa đăng nhập; 403 khi thiếu permissions:read", async function () {
      expect((await apiGet("/permissions", null)).status).to.eq(401);
      // member không có permissions:read
      expect((await apiGet("/permissions", memberToken)).status).to.eq(403);
    });
  });

  describe("Tương tác vai trò — quyền hiệu lực", function () {
    it("quyền hiệu lực = HỢP các permission của mọi role", async function () {
      const u = await makeUser({ email: "union@t.local", fullName: "Hợp Quyền", roleCodes: ["auditor", "tro-giang"] });
      const token = await login(u.email, u.password);
      const me = await apiGet("/me", token);
      expect(me.body.permissions.sort()).to.deep.eq(
        ["permissions:read", "roles:read", "users:read"].sort(),
      );
    });

    it("gán vai trò mới có hiệu lực ngay không cần token mới (BR-07)", async function () {
      const u = await makeUser({ email: "elevate@t.local", fullName: "Thăng Quyền", roleCodes: ["member"] });
      const token = await login(u.email, u.password);
      expect((await apiGet("/users", token)).status).to.eq(403);

      const grant = await apiSend("put", `/users/${u.user._id}/roles/${roles.auditor._id}`, adminToken);
      expect(grant.status).to.eq(204);
      expect((await apiGet("/users", token)).status).to.eq(200); // cùng token cũ
    });

    it("custom role permissions thay đổi ảnh hưởng ngay đến người mang vai trò", async function () {
      const role = (await apiSend("post", "/roles", adminToken, {
        code: "dang-ky",
        name: "Đăng Ký Môn",
        permissions: [],
      })).body;
      const u = await makeUser({ email: "holder@t.local", fullName: "Người Giữ Vai Trò", roleCodes: ["member", "dang-ky"] });
      const token = await login(u.email, u.password);
      expect((await apiGet("/users", token)).status).to.eq(403);

      await apiSend("put", `/roles/${role.id}/permissions`, adminToken, { permissions: ["users:read"] });
      expect((await apiGet("/users", token)).status).to.eq(200);

      await apiSend("put", `/roles/${role.id}/permissions`, adminToken, { permissions: [] });
      expect((await apiGet("/users", token)).status).to.eq(403);
      void User;
    });
  });
});
