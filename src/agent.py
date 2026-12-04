import os
import json
import re

from dotenv import load_dotenv
from google import genai

from src.tools import (
    search_pdf,
    get_document_overview,
    count_pages
)

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")


def get_ai_response(prompt):
    """Gửi yêu cầu đến Gemini AI."""

    if not API_KEY:
        raise ValueError("Chưa cấu hình GEMINI_API_KEY.")

    client = genai.Client(api_key=API_KEY)

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt
    )

    if not response.text:
        raise RuntimeError("Gemini không trả về nội dung.")

    return response.text.strip()


def choose_tool(question):
    """Agent phân tích và lựa chọn công cụ."""

    prompt = f"""
Bạn là bộ điều phối AI Agent.

Câu hỏi: {question}

Các công cụ:
1. search_pdf
2. get_document_overview
3. count_pages

Quy tắc:
- Hỏi số trang: count_pages.
- Yêu cầu tóm tắt: get_document_overview.
- Câu hỏi tìm kiếm thông tin: search_pdf.

Chỉ trả về JSON:
{{"tool": "search_pdf"}}
"""

    result = get_ai_response(prompt)

    try:
        result = re.sub(
            r"^```(?:json)?\s*|\s*```$",
            "",
            result.strip(),
            flags=re.IGNORECASE
        )

        plan = json.loads(result)

        allowed_tools = {
            "search_pdf",
            "get_document_overview",
            "count_pages"
        }

        if plan.get("tool") in allowed_tools:
            return plan["tool"]

    except (json.JSONDecodeError, TypeError):
        pass

    return "search_pdf"


def run_agent(question, pages):
    """Quy trình hoạt động chính của AI Agent."""

    # Bước 1: Lựa chọn công cụ
    selected_tool = choose_tool(question)

    # Bước 2: Thực thi công cụ
    if selected_tool == "count_pages":

        evidence = count_pages(pages)

    elif selected_tool == "get_document_overview":

        evidence = get_document_overview(pages)

    else:

        results = search_pdf(pages, question)

        evidence = "\n\n".join(
            [
                f"Trang {item['page']}: {item['text']}"
                for item in results
            ]
        )

    # Bước 3: Tổng hợp câu trả lời
    prompt = f"""
Bạn là AI Document Agent chuyên phân tích tài liệu PDF.

Câu hỏi:
{question}

Dữ liệu tài liệu:
{evidence}

Yêu cầu:
1. Trả lời bằng tiếng Việt.
2. Chỉ sử dụng thông tin từ tài liệu.
3. Không tự bịa thông tin.
4. Ghi số trang nếu có.
5. Nếu không tìm thấy thông tin, hãy nói rõ.
6. Chỉ sử dụng văn bản thuần.
7. Không sử dụng Markdown.
8. Không sử dụng dấu *, ** hoặc #.
9. Trình bày thành các đoạn văn dễ đọc.
"""

    answer = get_ai_response(prompt)

    return {
        "tool": selected_tool,
        "answer": answer
    }
