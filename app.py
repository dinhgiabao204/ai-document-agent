
import streamlit as st
import tempfile
import os

from src.document_loader import extract_pdf_pages
from src.agent import run_agent

st.set_page_config(
    page_title="AI Document Agent",
    page_icon="📄",
    layout="wide"
)

st.title("AI Document Agent")
st.write("Trợ lý AI đọc, phân tích và trả lời câu hỏi từ tài liệu PDF.")

uploaded_file = st.file_uploader(
    "Tải tài liệu PDF lên",
    type=["pdf"]
)

if uploaded_file is not None:

    st.success(f"Đã tải lên: {uploaded_file.name}")

    if st.button("Phân tích tài liệu"):

        with st.spinner("AI đang đọc tài liệu..."):

            temp_path = None

            try:
                with tempfile.NamedTemporaryFile(
                    delete=False,
                    suffix=".pdf"
                ) as temp_file:

                    temp_file.write(uploaded_file.getvalue())
                    temp_path = temp_file.name

                pages = extract_pdf_pages(temp_path)

                st.session_state["pages"] = pages
                st.session_state["filename"] = uploaded_file.name

                st.success(
                    f"Đọc thành công {len(pages)} trang!"
                )

            except Exception as e:
                st.error(f"Lỗi xử lý PDF: {e}")

            finally:
                if temp_path and os.path.exists(temp_path):
                    os.remove(temp_path)

if "pages" in st.session_state:

    st.divider()

    st.subheader("Đặt câu hỏi cho tài liệu")

    question = st.text_input(
        "Bạn muốn hỏi điều gì?",
        placeholder="Ví dụ: Hãy tóm tắt nội dung tài liệu..."
    )

    if st.button("Gửi câu hỏi"):

        if question.strip():

            with st.spinner("AI đang suy nghĩ..."):

                try:
                    result = run_agent(
                        question,
                        st.session_state["pages"]
                    )

                    st.subheader("Kết quả trả lời")

                    st.write(result["answer"])

                    st.caption(
                        f"Công cụ được sử dụng: {result['tool']}"
                    )

                except Exception as e:
                    st.error(f"Có lỗi xảy ra: {e}")

        else:
            st.warning("Vui lòng nhập câu hỏi.")
