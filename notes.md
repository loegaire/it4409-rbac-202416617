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

## Next steps
- Build backend and frontend in parallel.
- Run integration tests against isolated MongoDB.
- Create meaningful commits, deploy, capture real online evidence, replace report at the same Drive file ID.
