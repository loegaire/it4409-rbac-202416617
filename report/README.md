# Báo cáo Ex3 Fullstack RBAC — 202416617

## Sản phẩm

- `202416617_ToQuangThinh_Ex4_RBAC.pdf` — bản nộp, 25 trang A4.
- `202416617_ToQuangThinh_Ex4_RBAC.docx` — bản có thể chỉnh sửa.
- `content.md` — nội dung nguồn do generator tạo đồng thời.
- `screenshots/S00.png` … `screenshots/S19.png` — 20 ảnh bằng chứng được chèn trong báo cáo.
- `build_report.py` — tạo DOCX/PDF/Markdown từ cùng một nguồn.

## Build lại

Yêu cầu Python 3, `python-docx`, Pillow và LibreOffice:

```bash
python3 -m pip install python-docx pillow
python3 build_report.py
```

Generator kiểm tra đủ cả 20 ảnh trước khi chạy. Nếu thiếu ảnh, chương trình dừng và in danh sách file thiếu thay vì tạo báo cáo không đầy đủ.

## Kiểm tra nhanh

```bash
pdfinfo 202416617_ToQuangThinh_Ex4_RBAC.pdf | grep '^Pages:'
python3 -m py_compile build_report.py
```

Kết quả hiện tại: 25 trang, 20 ảnh inline, 17 bảng; không còn placeholder của template.
