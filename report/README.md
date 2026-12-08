# Báo cáo Ex3 Fullstack RBAC — 202416617

## Sản phẩm

- `202416617_ToQuangThinh_Ex4_RBAC.pdf` — bản nộp, 36 trang A4.
- `202416617_ToQuangThinh_Ex4_RBAC.docx` — bản chỉnh sửa trực tiếp từ mẫu giảng viên.
- `Ex3-RBAC-Template.docx` — file mẫu gốc tải từ Drive, được giữ để build lại.
- `content.md` — nội dung trích xuất từ chính DOCX đã chỉnh.
- `screenshots/S00.png` … `screenshots/S19.png` — 20 ảnh bằng chứng trong đúng khung mẫu.
- `build_from_template.py` — thay cell/placeholder và chèn ảnh vào template gốc, không tạo layout mới.

## Build lại

Yêu cầu Python 3, `python-docx`, Pillow và LibreOffice:

```bash
python3 -m pip install python-docx pillow
python3 build_from_template.py
```

Generator mở `Ex3-RBAC-Template.docx`, thay thông tin trên 53 bảng còn lại, chèn đủ 20 ảnh và xóa phần hướng dẫn theo yêu cầu. Nếu thiếu ảnh hoặc còn placeholder, chương trình dừng thay vì xuất báo cáo không đầy đủ.

## Kiểm tra nhanh

```bash
pdfinfo 202416617_ToQuangThinh_Ex4_RBAC.pdf | grep '^Pages:'
python3 -m py_compile build_from_template.py
```

Kết quả hiện tại: 36 trang, 20 ảnh inline, 53 bảng; giữ nguyên style, heading và số thứ tự của template.
