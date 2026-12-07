require("dotenv").config();
const express = require("express");
const mongoose = require("mongoose");
const cors = require("cors");
const { fail, detail } = require("./utils/http");

const app = express();

// CORS: chỉ cho phép các origin trong danh sách trắng (KHÔNG dùng cors() mở cho mọi origin)
const allowed = (process.env.CORS_ORIGINS || "")
  .split(",")
  .map((s) => s.trim())
  .filter(Boolean);
app.use(
  cors({
    origin: (origin, cb) => cb(null, !origin || allowed.includes(origin)),
    methods: ["GET", "POST", "PUT", "PATCH", "DELETE"],
    allowedHeaders: ["Authorization", "Content-Type"],
    exposedHeaders: ["Location"], // cho phép JS đọc header Location sau 201
  }),
);
app.use(express.json({ limit: "100kb" }));

// Vercel nạp app như một serverless function, không chạy nhánh listen() phía dưới.
// Cache promise để các request đồng thời dùng chung một lần kết nối MongoDB.
let dbPromise;
async function connectDatabase() {
  if (mongoose.connection.readyState === 1) return;
  if (!dbPromise) dbPromise = mongoose.connect(process.env.MONGODB_URI);
  try {
    await dbPromise;
  } catch (err) {
    dbPromise = undefined;
    throw err;
  }
}

app.use(async (req, res, next) => {
  if (!process.env.VERCEL) return next();
  try {
    await connectDatabase();
    next();
  } catch (err) {
    next(err);
  }
});

// Routes
app.use("/api/v1", require("./routes/auth")); // /auth/tokens, /me
app.use("/api/v1/users", require("./routes/users"));
app.use("/api/v1/roles", require("./routes/roles"));
app.use("/api/v1/permissions", require("./routes/permissions"));

// 404 cho endpoint không tồn tại
app.use((req, res) => fail(res, 404, "ENDPOINT_NOT_FOUND", `Không có endpoint ${req.method} ${req.path}.`));

// Error handler chung
// eslint-disable-next-line no-unused-vars
app.use((err, req, res, next) => {
  if (err.type === "entity.parse.failed") return fail(res, 400, "MALFORMED_JSON", "Body không phải JSON hợp lệ.");
  if (err.name === "ValidationError") {
    const details = Object.values(err.errors).map((e) =>
      detail(e.path, e.kind === "required" ? "REQUIRED" : "INVALID_VALUE", e.message),
    );
    return fail(res, 400, "VALIDATION_ERROR", "Dữ liệu đầu vào không hợp lệ.", details);
  }
  if (err.code === 11000) {
    // Xác định trường bị trùng từ err.keyPattern -> EMAIL_ALREADY_EXISTS / ROLE_CODE_EXISTS
    if (err.keyPattern && err.keyPattern.email) return fail(res, 409, "EMAIL_ALREADY_EXISTS", "Email đã được sử dụng.");
    if (err.keyPattern && err.keyPattern.code) return fail(res, 409, "ROLE_CODE_EXISTS", "Mã role đã tồn tại.");
    return fail(res, 409, "CONFLICT", "Dữ liệu bị trùng.");
  }
  console.error(err); // chi tiết chỉ ghi log phía server
  return fail(res, 500, "INTERNAL_ERROR", "Đã có lỗi phía server. Vui lòng thử lại sau.");
});

// Vercel cần default export là function; thuộc tính .app giữ import { app } cho test.
module.exports = app;
module.exports.app = app;

// Chỉ listen khi chạy trực tiếp (`node server.js`), không listen khi require cho test
if (require.main === module) {
  const PORT = Number(process.env.PORT || 3001);
  (async () => {
    try {
      await mongoose.connect(process.env.MONGODB_URI);
      console.log("Connected to MongoDB");
      app.listen(PORT, () => console.log(`Server running on http://localhost:${PORT}`));
    } catch (err) {
      console.error("MongoDB Error:", err.message);
      process.exit(1);
    }
  })();
}
