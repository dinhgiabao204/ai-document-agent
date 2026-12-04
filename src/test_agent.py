from src.document_loader import extract_pdf_pages
from src.agent import run_agent

pages = extract_pdf_pages("data/test.pdf")

question = "Hãy tóm tắt nội dung tài liệu này."

result = run_agent(question, pages)

print("CÔNG CỤ ĐƯỢC CHỌN:")
print(result["tool"])

print("\nKẾT QUẢ:")
print(result["answer"])