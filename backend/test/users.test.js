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
} = require("./helpers");
const User = require("../models/User");
const Role = require("../models/Role");

describe("Users API", function () {
  before(startDb);
  after(stopDb);

  let roles;
  let adminToken; // super-admin
  let managerToken; // user-manager
  let auditorToken; // auditor
  let memberToken; // member
  let managerId;

  beforeEach(async function () {
    await resetDb();
    roles = await seedBase();
    // 4 token chuẩn như Postman
    const admin = await makeUser({ email: "admin@t.local", fullName: "Quản Trị", roleCodes: ["super-admin"] });
    const manager = await makeUser({ email: "manager@t.local", fullName: "Quản Lý Người Dùng", roleCodes: ["user-manager"] });
    const auditor = await makeUser({ email: "auditor@t.local", fullName: "Kiểm Toán", roleCodes: ["auditor"] });
    const member = await makeUser({ email: "member@t.local", fullName: "Thành Viên", roleCodes: ["member"] });
    managerId = String(manager.user._id);
    adminToken = await login(admin.email, admin.password);
    managerToken = await login(manager.email, manager.password);
    auditorToken = await login(auditor.email, auditor.password);
    memberToken = await login(member.email, member.password);
  });

  describe("GET /users — phân trang, lọc, tìm kiếm", function () {
    beforeEach(async function () {
      // 7 user "nguyễn" active + 2 user khác + 1 locked, createdAt tăng dần
      for (let i = 1; i <= 7; i++) {
        await makeUser({ email: `nguyen${String(i).padStart(2, "0")}@t.local`, fullName: `Nguyễn Văn ${i}`, roleCodes: ["member"] });
      }
      await makeUser({ email: "tran@t.local", fullName: "Trần Thị B", roleCodes: ["member"] });
      await makeUser({ email: "locked@t.local", fullName: "Nguyễn Bị Khóa", roleCodes: ["member"], status: "locked" });
    });

    it("401 UNAUTHENTICATED khi không có token", async function () {
      const res = await apiGet("/users", null);
      expect(res.status).to.eq(401);
      expect(res.body.error.code).to.eq("UNAUTHENTICATED");
    });

    it("403 FORBIDDEN khi member gọi (không có users:read)", async function () {
      const res = await apiGet("/users", memberToken);
      expect(res.status).to.eq(403);
      expect(res.body.error.code).to.eq("FORBIDDEN");
    });

    it("T23 BR-09: header tự đặt X-User-Role không giúp member vượt quyền", async function () {
      const res = await apiGet("/users", memberToken).set("X-User-Role", "admin");
      expect(res.status).to.eq(403);
    });

    it("200: meta đúng khi page=2&limit=3&sort=fullName", async function () {
      const res = await apiGet("/users?page=2&limit=3&sort=fullName", auditorToken);
      expect(res.status).to.eq(200);
      expect(res.body.meta).to.deep.eq({ page: 2, limit: 3, totalItems: 13, totalPages: 5 });
      expect(res.body.data).to.have.lengthOf(3);
      const names = res.body.data.map((u) => u.fullName);
      expect(names).to.deep.eq([...names].sort((a, b) => a.localeCompare(b)));
      // trang 2 với limit 3 bắt đầu từ bản ghi thứ 4 theo fullName
      const all = await apiGet("/users?limit=100&sort=fullName", auditorToken);
      const sorted = all.body.data.map((u) => u.fullName);
      expect(names).to.deep.eq(sorted.slice(3, 6));
    });

    it("200: q + status chỉ trả bản ghi khớp, không trả deleted; q 1 ký tự -> 400", async function () {
      const res = await apiGet("/users?q=nguyen&status=active", auditorToken);
      expect(res.status).to.eq(200);
      // $regex khớp email ASCII (7 user nguyenNN) — không khớp "Nguyễn" có dấu
      expect(res.body.data.length).to.eq(7);
      for (const u of res.body.data) {
        expect(/nguyen/i.test(u.email) || /nguyễn/i.test(u.fullName)).to.be.true;
        expect(u.status).to.eq("active");
      }

      const res2 = await apiGet("/users?q=Trần", auditorToken);
      expect(res2.body.data.length).to.eq(1);

      await makeUser({ email: "deleted@t.local", fullName: "Đã Xóa", roleCodes: ["member"], status: "deleted" });
      const res3 = await apiGet("/users?q=deleted", auditorToken);
      expect(res3.body.data.length).to.eq(0);
      // deleted không bị đếm trong tổng
      const res4 = await apiGet("/users", auditorToken);
      expect(res4.body.meta.totalItems).to.eq(13);

      const bad = await apiGet("/users?q=n", auditorToken);
      expect(bad.status).to.eq(400);
      expect(bad.body.error.code).to.eq("INVALID_QUERY_PARAMETER");
      expect(bad.body.error.details[0].field).to.eq("q");
    });

    it("lọc theo roleId chỉ trả user mang vai trò đó (không tính deleted)", async function () {
      const res = await apiGet(`/users?roleId=${roles.auditor._id}`, auditorToken);
      expect(res.status).to.eq(200);
      expect(res.body.data.length).to.eq(1);
      expect(res.body.data[0].email).to.eq("auditor@t.local");
      // deleted user có cùng role bị loại khỏi danh sách
      const del = (await makeUser({ email: "aud-del@t.local", fullName: "Auditor Đã Xóa", roleCodes: ["auditor"] })).user;
      del.status = "deleted";
      await del.save();
      const res2 = await apiGet(`/users?roleId=${roles.auditor._id}`, auditorToken);
      expect(res2.body.data.length).to.eq(1);
    });

    it("400 INVALID_QUERY_PARAMETER cho limit=500, sort=password, page=0", async function () {
      const cases = [
        ["/users?limit=500", "limit"],
        ["/users?sort=password", "sort"],
        ["/users?page=0", "page"],
        ["/users?status=banned", "status"],
        ["/users?roleId=khonghople", "roleId"],
      ];
      for (const [url, field] of cases) {
        const res = await apiGet(url, auditorToken);
        expect(res.status).to.eq(400, url);
        expect(res.body.error.code).to.eq("INVALID_QUERY_PARAMETER", url);
        expect(res.body.error.details.map((d) => d.field)).to.include(field, url);
      }
    });

    it("200: mỗi user có dạng view chuẩn (id, roles summary, không lộ _id/passwordHash)", async function () {
      const res = await apiGet("/users?limit=1", auditorToken);
      const u = res.body.data[0];
      expect(Object.keys(u).sort()).to.deep.eq(
        ["createdAt", "email", "fullName", "id", "lastLoginAt", "phone", "roles", "status", "updatedAt"].sort(),
      );
      // 4 user đăng nhập trong beforeEach nên lastLoginAt là Date
      expect(new Date(u.lastLoginAt).toString()).to.not.eq("Invalid Date");
      for (const r of u.roles) expect(Object.keys(r).sort()).to.deep.eq(["code", "id", "name"].sort());
    });

    it("sắp xếp -createdAt mặc định; không trùng/sót giữa các trang nhờ _id tie-break", async function () {
      const p1 = await apiGet("/users?page=1&limit=4", auditorToken);
      const p2 = await apiGet("/users?page=2&limit=4", auditorToken);
      const p3 = await apiGet("/users?page=3&limit=4", auditorToken);
      const ids = [...p1.body.data, ...p2.body.data, ...p3.body.data].map((u) => u.id);
      expect(new Set(ids).size).to.eq(ids.length);
    });
  });

  describe("POST /users", function () {
    const validBody = {
      email: "le.cuong@t.local",
      fullName: "Lê Văn Cường",
      phone: "+84901112233",
      password: "Init@2026",
    };

    it("201: tạo hợp lệ, có Location, không có passwordHash, mặc định vai trò member", async function () {
      const res = await apiSend("post", "/users", managerToken, validBody);
      expect(res.status).to.eq(201);
      expect(res.headers.location).to.match(/\/users\/[a-f0-9]{24}$/i);
      expect(res.body.email).to.eq(validBody.email);
      expect(res.body).to.not.have.property("passwordHash");
      expect(res.body.roles.map((r) => r.code)).to.deep.eq(["member"]);
    });

    it("T09: tạo với roleIds [super-admin] khi caller là user-manager -> 403 PRIVILEGE_ESCALATION", async function () {
      const res = await apiSend("post", "/users", managerToken, {
        ...validBody,
        roleIds: [String(roles["super-admin"]._id)],
      });
      expect(res.status).to.eq(403);
      expect(res.body.error.code).to.eq("PRIVILEGE_ESCALATION");
    });

    it("201: super-admin được gán roleIds, nhưng roleIds trùng được khử; 403 FORBIDDEN khi không có roles:assign", async function () {
      const ok = await apiSend("post", "/users", adminToken, {
        ...validBody,
        email: "multi@t.local",
        roleIds: [String(roles.auditor._id), String(roles.auditor._id)],
      });
      expect(ok.status).to.eq(201);
      expect(ok.body.roles.map((r) => r.code)).to.deep.eq(["auditor"]);

      const noAssign = await apiSend("post", "/users", auditorToken, {
        ...validBody,
        email: "noassign@t.local",
        roleIds: [String(roles.member._id)],
      });
      expect(noAssign.status).to.eq(403);
      expect(noAssign.body.error.code).to.eq("FORBIDDEN");
    });

    it("400 ROLE_NOT_FOUND khi roleIds chứa id không tồn tại", async function () {
      const res = await apiSend("post", "/users", adminToken, {
        ...validBody,
        email: "ghost-role@t.local",
        roleIds: ["000000000000000000000000"],
      });
      expect(res.status).to.eq(400);
      expect(res.body.error.code).to.eq("ROLE_NOT_FOUND");
    });

    it("T07: trùng email -> 409 EMAIL_ALREADY_EXISTS (kể cả user đã xóa mềm)", async function () {
      await apiSend("post", "/users", managerToken, validBody);
      const dup = await apiSend("post", "/users", managerToken, validBody);
      expect(dup.status).to.eq(409);
      expect(dup.body.error.code).to.eq("EMAIL_ALREADY_EXISTS");

      const u = await User.findOne({ email: validBody.email });
      u.status = "deleted";
      await u.save();
      const dupDeleted = await apiSend("post", "/users", managerToken, validBody);
      expect(dupDeleted.status).to.eq(409);
    });

    it("T08: mật khẩu yếu -> 400 với issue WEAK_PASSWORD", async function () {
      const res = await apiSend("post", "/users", managerToken, { ...validBody, password: "123" });
      expect(res.status).to.eq(400);
      expect(res.body.error.code).to.eq("VALIDATION_ERROR");
      const pw = res.body.error.details.find((d) => d.field === "password");
      expect(pw.issue).to.eq("WEAK_PASSWORD");
    });

    it("400 FIELD_NOT_ALLOWED cho trường lạ (status, isAdmin, roles), email sai định dạng", async function () {
      const res = await apiSend("post", "/users", managerToken, { ...validBody, status: "locked", isAdmin: true });
      expect(res.status).to.eq(400);
      const fields = res.body.error.details.map((d) => d.field);
      expect(fields).to.include.members(["status", "isAdmin"]);
      expect(res.body.error.details.find((d) => d.field === "status").issue).to.eq("FIELD_NOT_ALLOWED");

      const badEmail = await apiSend("post", "/users", managerToken, { ...validBody, email: "khong-phai-email" });
      expect(badEmail.status).to.eq(400);
      expect(badEmail.body.error.details.map((d) => d.field)).to.include("email");
    });

    it("403 FORBIDDEN khi member không có users:create", async function () {
      const res = await apiSend("post", "/users", memberToken, validBody);
      expect(res.status).to.eq(403);
      expect(res.body.error.code).to.eq("FORBIDDEN");
    });
  });

  describe("GET/PATCH/DELETE /users/:userId", function () {
    let target;

    beforeEach(async function () {
      target = (await apiSend("post", "/users", managerToken, {
        email: "patch-me@t.local",
        fullName: "Cần Sửa",
        phone: "+84900000001",
        password: "Init@2026",
      })).body;
    });

    it("200: GET chi tiết; 404 USER_NOT_FOUND cho id sai định dạng và id không tồn tại", async function () {
      const ok = await apiGet(`/users/${target.id}`, managerToken);
      expect(ok.status).to.eq(200);
      expect(ok.body.email).to.eq("patch-me@t.local");

      const badId = await apiGet("/users/abc", adminToken);
      expect(badId.status).to.eq(404);
      expect(badId.body.error.code).to.eq("USER_NOT_FOUND");

      const missing = await apiGet(`/users/${"0".repeat(24)}`, adminToken);
      expect(missing.status).to.eq(404);
      expect(missing.body.error.code).to.eq("USER_NOT_FOUND");
    });

    it("T10: PATCH { phone } chỉ sửa phone, các trường khác giữ nguyên", async function () {
      const res = await apiSend("patch", `/users/${target.id}`, managerToken, { phone: "+84911222333" });
      expect(res.status).to.eq(200);
      expect(res.body.phone).to.eq("+84911222333");
      expect(res.body.fullName).to.eq("Cần Sửa");
      expect(res.body.email).to.eq("patch-me@t.local");
      expect(res.body.status).to.eq("active");
    });

    it("T11: PATCH { roles } -> 400 FIELD_NOT_ALLOWED; PATCH password/id cũng vậy (mass assignment)", async function () {
      for (const payload of [{ roles: [String(roles.member._id)] }, { password: "NewPass@1" }, { id: "000000000000000000000000" }, { passwordHash: "x" }]) {
        const res = await apiSend("patch", `/users/${target.id}`, managerToken, payload);
        expect(res.status).to.eq(400, JSON.stringify(payload));
        expect(res.body.error.details[0].issue).to.eq("FIELD_NOT_ALLOWED");
      }
      const after = await apiGet(`/users/${target.id}`, managerToken);
      expect(after.body.id).to.eq(target.id); // không bị mass assignment
    });

    it("T12: user-manager tự khóa chính mình -> 403 SELF_ACTION_FORBIDDEN", async function () {
      const res = await apiSend("patch", `/users/${managerId}`, managerToken, { status: "locked" });
      expect(res.status).to.eq(403);
      expect(res.body.error.code).to.eq("SELF_ACTION_FORBIDDEN");
    });

    it("409 LAST_SUPER_ADMIN khi khóa super-admin active cuối cùng; được phép khi còn super-admin khác", async function () {
      // admin@t.local là super-admin active duy nhất (caller là user-manager)
      const adminDoc = await User.findOne({ email: "admin@t.local" });
      const res = await apiSend("patch", `/users/${adminDoc._id}`, managerToken, { status: "locked" });
      expect(res.status).to.eq(409);
      expect(res.body.error.code).to.eq("LAST_SUPER_ADMIN");

      // tạo thêm super-admin active bằng cách gán trực tiếp trong CSDL
      const another = (await makeUser({ email: "another-admin@t.local", fullName: "Admin Hai", roleCodes: ["member"] })).user;
      await User.updateOne({ _id: another._id }, { $addToSet: { roles: roles["super-admin"]._id } });
      const res2 = await apiSend("patch", `/users/${adminDoc._id}`, managerToken, { status: "locked" });
      expect(res2.status).to.eq(200);
      expect(res2.body.status).to.eq("locked");
    });

    it("409 EMAIL_ALREADY_EXISTS khi đổi email sang email đã có", async function () {
      const other = await makeUser({ email: "taken@t.local", fullName: "Đã Chiếm", roleCodes: ["member"] });
      const res = await apiSend("patch", `/users/${target.id}`, managerToken, { email: "taken@t.local" });
      expect(res.status).to.eq(409);
      expect(res.body.error.code).to.eq("EMAIL_ALREADY_EXISTS");
      void other;
    });

    it("T17: DELETE (super-admin) xóa mềm -> 204; sau đó GET -> 404, đăng nhập -> 401, GET /users không trả", async function () {
      const del = await apiSend("delete", `/users/${target.id}`, adminToken);
      expect(del.status).to.eq(204);
      expect(del.text).to.eq("");

      const gone = await apiGet(`/users/${target.id}`, managerToken);
      expect(gone.status).to.eq(404);

      const list = await apiGet("/users?q=patch-me&status=active", managerToken);
      expect(list.body.data).to.have.lengthOf(0);

      const loginRes = await postJson("/auth/tokens", {
        grantType: "password",
        email: "patch-me@t.local",
        password: "Init@2026",
      });
      expect(loginRes.status).to.eq(401);
    });

    it("DELETE (super-admin): 403 SELF_ACTION_FORBIDDEN khi tự xóa; 409 LAST_SUPER_ADMIN khi xóa admin cuối", async function () {
      const adminDoc = await User.findOne({ email: "admin@t.local" });
      const self = await apiSend("delete", `/users/${adminDoc._id}`, adminToken);
      expect(self.status).to.eq(403);
      expect(self.body.error.code).to.eq("SELF_ACTION_FORBIDDEN");

      // caller có users:delete nhưng KHÔNG phải super-admin: admin@t.local là super-admin active duy nhất
      const deleterRole = await Role.create({ code: "xoa-nguoi", name: "Người Xóa", permissions: ["users:delete"] });
      const deleter = await makeUser({ email: "deleter@t.local", fullName: "Người Xóa Test", roleCodes: ["member", "xoa-nguoi"] });
      const deleterToken = await login(deleter.email, deleter.password);
      const res = await apiSend("delete", `/users/${adminDoc._id}`, deleterToken);
      expect(res.status).to.eq(409);
      expect(res.body.error.code).to.eq("LAST_SUPER_ADMIN");
    });

    it("T16: DELETE cần users:delete — user-manager -> 403 FORBIDDEN", async function () {
      const del = await apiSend("delete", `/users/${target.id}`, managerToken);
      expect(del.status).to.eq(403);
      expect(del.body.error.code).to.eq("FORBIDDEN");
      // token super-admin mới xóa được
      const del2 = await apiSend("delete", `/users/${target.id}`, adminToken);
      expect(del2.status).to.eq(204);
    });
  });

  describe("Vai trò của người dùng", function () {
    let target;

    beforeEach(async function () {
      target = (await apiSend("post", "/users", adminToken, {
        email: "roles-target@t.local",
        fullName: "Đích Gán Vai Trò",
        password: "Init@2026",
      })).body;
    });

    it("UR1: GET /users/:id/roles trả summary + meta.totalItems", async function () {
      const res = await apiGet(`/users/${target.id}/roles`, auditorToken);
      expect(res.status).to.eq(200);
      expect(res.body.meta).to.deep.eq({ totalItems: 1 });
      expect(res.body.data[0].code).to.eq("member");
      expect(res.body.data[0]).to.not.have.property("permissions");
    });

    it("T13/T14: PUT gán vai trò idempotent (204 hai lần, không trùng); gán super-admin khi là user-manager -> 403", async function () {
      const ok1 = await apiSend("put", `/users/${target.id}/roles/${roles.auditor._id}`, managerToken);
      const ok2 = await apiSend("put", `/users/${target.id}/roles/${roles.auditor._id}`, managerToken);
      expect(ok1.status).to.eq(204);
      expect(ok2.status).to.eq(204);
      const list = await apiGet(`/users/${target.id}/roles`, managerToken);
      expect(list.body.data.map((r) => r.code)).to.deep.eq(["member", "auditor"]);

      const esc = await apiSend("put", `/users/${target.id}/roles/${roles["super-admin"]._id}`, managerToken);
      expect(esc.status).to.eq(403);
      expect(esc.body.error.code).to.eq("PRIVILEGE_ESCALATION");

      const after = await apiGet(`/users/${target.id}/roles`, managerToken);
      expect(after.body.data.map((r) => r.code)).to.not.include("super-admin");
    });

    it("404 ROLE_NOT_FOUND khi gán vai trò không tồn tại", async function () {
      const res = await apiSend("put", `/users/${target.id}/roles/${"0".repeat(24)}`, managerToken);
      expect(res.status).to.eq(404);
      expect(res.body.error.code).to.eq("ROLE_NOT_FOUND");
    });

    it("DELETE gỡ vai trò: 204 kể cả khi không có; 403 tự gỡ của mình; 409 LAST_SUPER_ADMIN", async function () {
      const absent = await apiSend("delete", `/users/${target.id}/roles/${roles.auditor._id}`, managerToken);
      expect(absent.status).to.eq(204);

      const self = await apiSend("delete", `/users/${managerId}/roles/${roles["user-manager"]._id}`, managerToken);
      expect(self.status).to.eq(403);
      expect(self.body.error.code).to.eq("SELF_ACTION_FORBIDDEN");

      // caller có ĐỦ mọi quyền (nhưng không qua role super-admin); gỡ super-admin khỏi admin active DUY NHẤT -> 409
      const allPerms = (await require("../models/Permission").find({})).map((p) => p.code);
      const assignerRole = await Role.create({ code: "gan-vai-tro", name: "Người Gán Vai Trò", permissions: allPerms });
      const assigner = await makeUser({ email: "assigner@t.local", fullName: "Người Gán Test", roleCodes: ["member", "gan-vai-tro"] });
      const assignerToken = await login(assigner.email, assigner.password);
      const adminDoc = await User.findOne({ email: "admin@t.local" });
      const res = await apiSend("delete", `/users/${adminDoc._id}/roles/${roles["super-admin"]._id}`, assignerToken);
      expect(res.status).to.eq(409);
      expect(res.body.error.code).to.eq("LAST_SUPER_ADMIN");
    });

    it("T15 BR-07: gỡ vai trò có hiệu lực NGAY — token cũ bị 403 ở request tiếp theo", async function () {
      // A là auditor do super-admin tạo
      const a = await makeUser({ email: "revoked@t.local", fullName: "Bị Thu Hồi", roleCodes: ["auditor"] });
      const aToken = await login(a.email, a.password);
      expect((await apiGet("/users", aToken)).status).to.eq(200);

      const remove = await apiSend("delete", `/users/${a.user._id}/roles/${roles.auditor._id}`, adminToken);
      expect(remove.status).to.eq(204);

      const denied = await apiGet("/users", aToken);
      expect(denied.status).to.eq(403);
      expect(denied.body.error.code).to.eq("FORBIDDEN");
    });
  });
});
