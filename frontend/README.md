# Frontend – Quản lý Người dùng & Phân quyền (RBAC)

Single-file React 18 SPA (`index.html`) built with CDN React/ReactDOM/Babel and Axios,
following the IT4409 Fullstack RBAC brief (Ex3).

## Run

Serve the `frontend/` folder over HTTP (do **not** open with `file://` — the browser
origin will be `null` and CORS will block every request):

```bash
cd frontend
python3 -m http.server 5500
# open http://127.0.0.1:5500
```

By default the app calls `http://localhost:3001/api/v1`.

## Pointing the app at another backend (deployment)

The base URL is resolved at load time:

```js
const API_BASE = window.RBAC_API_BASE || "http://localhost:3001/api/v1";
```

No component needs to change — inject the online backend before the app script runs:

```html
<script>window.RBAC_API_BASE = "https://your-online-backend.example.com/api/v1";</script>
```

For the GitHub Pages deployment this script tag is added to `index.html` (or set via a
small deployment step) and the SPA keeps working unchanged against the mock/online backend.

## Behavior highlights

- Login via `POST /auth/tokens`; token stored in **sessionStorage** (`rbac_token`) and
  attached as `Authorization: Bearer …` **only** in the Axios request interceptor —
  no component ever sets the header directly.
- Centralized response interceptor normalizes every error to
  `{ status, code, message, details }`, maps network/CORS/timeout failures to
  `NETWORK_ERROR`, and handles `401` (except on the login endpoint) by clearing the
  token, dispatching `auth:expired`, and returning to the login screen.
- Tabs and buttons render strictly from `me.permissions` (UI convenience only; the
  backend remains the security boundary).
- Users tab: 400 ms debounced backend search (only sends `q` with ≥ 2 chars), status /
  role filters, sort selector, page-size 5/10/20, continuous row numbering, Prev/Next
  disabled at bounds, auto page retreat when the last row of the last page is deleted.
- Create/Edit user modal: full client validation per the brief, normalized payload
  (trim, lowercase email, empty phone → `null`), PATCH sends only changed fields,
  server `400` `details[].field` and `409 EMAIL_ALREADY_EXISTS` shown under the right
  inputs; role checkboxes disabled when a role grants permissions the caller lacks.
- Role assignment modal uses `Promise.allSettled` so independent PUT/DELETE role
  operations are all attempted and each failure is reported individually; self role
  removal is disabled (BR-03).
- Roles tab with grouped-permission role modal (checkboxes grouped by `resource`),
  system-role protection, over-privilege disabling, and `reloadMe()` after saves so
  permission changes to the caller's own roles take effect immediately.
- All mutating actions refetch the lists from the API (no local state patching) and
  every save/confirm button disables while its request is pending.
- Toasts auto-dismiss after 4 s; destructive actions require a confirmation dialog.
- Responsive at the 768 px breakpoint: horizontally scrollable tables, 95 % width
  modals, and ≥ 44 px touch targets on mobile.

## Static verification performed

- Zero occurrences of `.then(`, `TODO`, `FIXME`, `stub` in the file.
- `Authorization` appears only inside the request interceptor.
- The `text/babel` script compiles cleanly with `@babel/standalone` (`react` preset)
  and parses as a plain function body.
- A jsdom smoke test mounted the real `index.html` against a mock RBAC backend and
  verified: login page, 401 error display, successful login → sessionStorage token,
  header identity, users table with `(bạn)` marker, permission-gated "+ Thêm người
  dùng", duplicate-email `409` field error, successful create with list refetch, roles
  table, My Profile permissions, and logout.
