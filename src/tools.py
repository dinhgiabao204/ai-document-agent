import re


def search_pdf(pages, query, max_results=5):
    """
    Tìm kiếm nội dung liên quan trong tài liệu PDF.
    """

    keywords = [
        word.lower()
        for word in re.findall(r"\w+", query)
        if len(word) > 2
    ]

    results = []

    for page in pages:
        paragraphs = page["text"].split("\n")

        for paragraph in paragraphs:
            paragraph = paragraph.strip()

            if not paragraph:
                continue

            content = paragraph.lower()

            score = sum(
                content.count(keyword)
                for keyword in keywords
            )

            if score > 0:
                results.append({
                    "page": page["page"],
                    "score": score,
                    "text": paragraph
                })

    results.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    return results[:max_results]


def get_document_overview(pages):
    """
    Lấy nội dung tài liệu để phục vụ tóm tắt.
    """

    content = []

    for page in pages:
        content.append(
            f"[Trang {page['page']}]\n{page['text']}"
        )

    return "\n\n".join(content)[:15000]


def count_pages(pages):
    """
    Đếm số trang PDF.
    """

    return len(pages)
