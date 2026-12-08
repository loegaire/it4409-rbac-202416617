# RBAC assignment working notes

## Verified inputs
- Student: Tô Quang Thịnh, MSSV 202416617, submission row 72.
- Brief: `artifacts/Ex3-Fullstack-RBAC-20261.pdf` (44 pages), downloaded with gog.
- Report template: `artifacts/Ex3-RBAC-Template.docx`, downloaded with gog.
- Public repository reserved: https://github.com/loegaire/it4409-rbac-202416617
- Intended frontend URL reserved: https://loegaire.github.io/it4409-rbac-202416617/
- Public placeholder report reserved: https://drive.google.com/file/d/1JYPLLp4LVgWXrJdK_MNOHznm9M4jZkJs/view?usp=sharing
- Submission sheet `Assignment 08 - Backend` G72:I72 contains all three reserved links.

## Implementation contract
- Express 5 + Mongoose, MongoDB, JWT containing only `sub`.
- React 18 CDN + Axios in `frontend/index.html`; sessionStorage token.
- Implement all A1/M1/U1-U5/UR1-UR3/R1-R5/RP1-RP2/P1 endpoints and T01-T24.
- No `.then()` API chains, no mass assignment, no password hash in responses.

## Failed attempts
- First template download used `--format=docx` on an already-DOCX Drive file; retried without format successfully.
- First `gh repo create` used unsupported `--json`; retried without it successfully.
- Public Drive share required `--force`; retried and verified `anyoneWithLink` reader permission.

## Verified implementation and deployment
- Local integration suite: 68/68 passing; Postman online: 43 requests, 56 assertions, 0 failed.
- Production frontend: https://loegaire.github.io/it4409-rbac-202416617/
- Production API: https://it4409-rbac-202416617-api.vercel.app/api/v1
- Atlas M0 cluster `it4409-rbac`, AWS Singapore, database `it4409_rbac`; scoped user `202416617` with `readWrite@it4409_rbac`.
- Production seeded with 10 permissions, 5 roles, 10 users; Tô Quang Thịnh is first under default `-createdAt` sorting.
- Real browser found Babel latest emitted automatic-runtime imports; fixed by pinning Babel 7.28.4 and verified admin/member/mobile views.
- First Vercel production returned FUNCTION_INVOCATION_FAILED because `{ app }` was not a function export; fixed default function export and verified API/CORS.
- Initial Newman run exposed collection fixture bugs (placeholder URL, response.status vs code, malformed helper headers, only one T13 call); fixed and reran to 56/56 assertions passing.

## Final report verification
- Completed report directly from `Ex3-RBAC-Template.docx` (not a new layout): 36 A4 pages, 53 tables, 20 inline images.
- AI declaration explicitly assigns Frontend and system architecture to the student; backend/tests, deployment, evidence and report support to Coding agent.
- Drive file ID `1JYPLLp4LVgWXrJdK_MNOHznm9M4jZkJs` replaced with the template-based PDF and downloaded again; SHA-256 matches local exactly.
- Report README and build script use `build_from_template.py`; obsolete new-layout generator was deleted.
