from dotenv import load_dotenv
from google import genai
import os

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
model = os.getenv("GEMINI_MODEL")

client = genai.Client(api_key=api_key)

response = client.models.generate_content(
    model=model,
    contents="""
    Hãy giới thiệu ngắn gọn về trí tuệ nhân tạo bằng tiếng Việt.

    YÊU CẦU ĐỊNH DẠNG:
    - Chỉ trả về văn bản thuần (Plain Text).
    - Không sử dụng Markdown.
    - Không sử dụng dấu *, **, # hoặc ký hiệu trang trí.
    - Không dùng dấu gạch đầu dòng.
    - Chia nội dung thành các đoạn văn rõ ràng.
    - Sử dụng tiêu đề thông thường nếu cần.
    - Trình bày chuyên nghiệp, dễ đọc.
    """
)

print(response.text)
