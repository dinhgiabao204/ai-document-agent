from pypdf import PdfReader


def extract_pdf_pages(pdf_file):
    """
    Đọc file PDF và trích xuất nội dung từng trang.

    Args:
        pdf_file: Đường dẫn PDF hoặc file object.

    Returns:
        Danh sách nội dung theo từng trang.
    """

    try:
        # Đọc file PDF
        reader = PdfReader(pdf_file)

        # Kiểm tra PDF có bị mã hóa không
        if reader.is_encrypted:
            raise ValueError("PDF đang được bảo vệ bằng mật khẩu.")

        pages = []

        # Duyệt từng trang
        for page_number, page in enumerate(reader.pages, start=1):

            # Trích xuất văn bản
            text = page.extract_text() or ""

            pages.append({
                "page": page_number,
                "text": text.strip()
            })

        return pages

    except Exception as error:
        raise RuntimeError(
            f"Không thể đọc tài liệu PDF: {error}"
        )


def get_pdf_info(pdf_file):
    """
    Lấy thông tin cơ bản của tài liệu PDF.
    """

    reader = PdfReader(pdf_file)

    return {
        "total_pages": len(reader.pages),
        "metadata": reader.metadata
    }
