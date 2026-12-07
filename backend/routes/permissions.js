const express = require("express");
const Permission = require("../models/Permission");
const { authenticate, requirePermission } = require("../middleware/auth");
const { fail, pageMeta } = require("../utils/http");

const router = express.Router();
router.use(authenticate);

const permissionView = (p) => ({
  id: String(p._id),
  code: p.code,
  resource: p.resource,
  action: p.action,
  description: p.description,
});

// GET /permissions?resource=users — danh mục cố định, chỉ đọc (P1)
router.get("/", requirePermission("permissions:read"), async (req, res) => {
  const { resource } = req.query;
  const filter = resource ? { resource: String(resource) } : {};
  const items = await Permission.find(filter).sort({ resource: 1, code: 1 });
  res.json({ data: items.map(permissionView), meta: pageMeta(1, Math.max(items.length, 1), items.length) });
});

module.exports = router;
