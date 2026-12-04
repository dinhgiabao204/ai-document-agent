# AI Document Agent

Ứng dụng AI hỗ trợ đọc, phân tích và hỏi đáp trên tài liệu PDF. Người
dùng tải tài liệu lên giao diện web, nhập câu hỏi bằng ngôn ngữ tự nhiên
và nhận câu trả lời được tạo bởi Gemini.

Dự án được thực hiện trong khuôn khổ **Nhiệm vụ 15 -- Triển khai một dự
án nhỏ liên quan đến Agentic AI**.

## 1. Mục tiêu

- Tải lên và trích xuất nội dung từ tài liệu PDF.
- Cho phép người dùng đặt câu hỏi về nội dung tài liệu.
- Sử dụng Gemini API để phân tích yêu cầu và tạo câu trả lời.
- Thể hiện quy trình Agent cơ bản: phân tích câu hỏi, lựa chọn công cụ
  phù hợp, thực thi công cụ và tổng hợp kết quả.
- Cung cấp giao diện web đơn giản bằng Streamlit.

## 2. Chức năng chính

- **Upload PDF:** Người dùng chọn tài liệu PDF trực tiếp trên giao
  diện.
- **Đọc tài liệu:** Trích xuất văn bản từ PDF theo từng trang.
- **AI Agent:** Phân tích câu hỏi và lựa chọn công cụ xử lý.
- **Công cụ xử lý tài liệu:** Tìm kiếm nội dung, lấy tổng quan tài
  liệu và đếm số trang.
- **Hỏi đáp bằng Gemini:** Tạo câu trả lời dựa trên nội dung tài liệu
  được cung cấp.
- **Giao diện Streamlit:** Hiển thị quá trình tải tài liệu, nhập câu
  hỏi và kết quả trả lời.

## 3. Công nghệ sử dụng

Công nghệ Vai trò

---

Python Ngôn ngữ lập trình chính
Google Gemini API Phân tích yêu cầu và tạo câu trả lời
Streamlit Xây dựng giao diện web
pypdf Đọc và trích xuất văn bản PDF
python-dotenv Đọc cấu hình từ file môi trường `.env`
Git và GitHub Quản lý mã nguồn

## 4. Cấu trúc dự án

```text
ai-document-agent/
│
├── assets/
│   └── screenshots/          # Ảnh minh họa ứng dụng
│
├── data/                     # Tài liệu PDF kiểm thử cục bộ
│
├── docs/
│   └── report.md             # Báo cáo dự án
│
├── src/
│   ├── __init__.py
│   ├── agent.py              # Điều phối AI Agent và gọi Gemini
│   ├── document_loader.py    # Đọc và trích xuất nội dung PDF
│   ├── tools.py              # Các công cụ xử lý tài liệu
│   └── test_agent.py         # Kiểm thử AI Agent
│
├── .env                      # API key và cấu hình cá nhân (không đưa lên GitHub)
├── .env.example              # Mẫu cấu hình môi trường
├── .gitignore
├── app.py                    # Ứng dụng Streamlit
├── requirements.txt          # Danh sách thư viện
├── README.md
└── test_gemini.py            # Kiểm tra kết nối Gemini API
```

## 5. Cài đặt và chạy dự án

### Yêu cầu

- Python đã được cài đặt.
- Git đã được cài đặt.
- Gemini API key hợp lệ.
- Có tài liệu PDF để kiểm thử.

### Bước 1: Clone repository

```bash
git clone https://github.com/dinhgiabao204/ai-document-agent.git
cd ai-document-agent
```

### Bước 2: Tạo môi trường ảo

```bash
python -m venv venv
```

Kích hoạt trên Windows Git Bash:

```bash
source venv/Scripts/activate
```

Trên Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### Bước 3: Cài đặt thư viện

```bash
pip install -r requirements.txt
```

Nếu Streamlit chưa có trong môi trường:

```bash
pip install streamlit
```

### Bước 4: Cấu hình Gemini API

Tạo file `.env` tại thư mục gốc dự án:

```env
GEMINI_API_KEY=YOUR_GEMINI_API_KEY
GEMINI_MODEL=YOUR_SUPPORTED_MODEL
```

Thay các giá trị mẫu bằng API key và tên model được hỗ trợ, phù hợp với
cấu hình đang sử dụng trong Google AI Studio.

**Bảo mật:** Không chia sẻ API key và không commit file `.env` lên
GitHub. File `.env` cần được khai báo trong `.gitignore`.

### Bước 5: Chạy ứng dụng

```bash
streamlit run app.py
```

Mở địa chỉ local mà Streamlit hiển thị trong Terminal, thường là:

```text
http://localhost:8501
```

## 6. Hướng dẫn sử dụng

1.  Mở ứng dụng trên trình duyệt.
2.  Chọn và tải lên một file PDF.
3.  Nhấn nút phân tích tài liệu.
4.  Nhập câu hỏi về nội dung PDF, ví dụ:
    `Hãy tóm tắt nội dung tài liệu này bằng tiếng Việt có dấu.`
5.  Nhấn nút gửi câu hỏi.
6.  Xem câu trả lời và công cụ mà Agent đã lựa chọn.

## 7. Quy trình hoạt động

```text
Người dùng tải PDF
        |
        v
Streamlit nhận file
        |
        v
Document Loader trích xuất văn bản
        |
        v
Người dùng nhập câu hỏi
        |
        v
AI Agent phân tích yêu cầu
        |
        v
Lựa chọn và thực thi công cụ
        |
        v
Gemini tổng hợp câu trả lời
        |
        v
Streamlit hiển thị kết quả
```

## 8. Kiểm thử

Kiểm tra kết nối Gemini:

```bash
python test_gemini.py
```

Kiểm thử Agent với tài liệu PDF mẫu (đảm bảo đường dẫn PDF trong file
kiểm thử chính xác):

```bash
python -m src.test_agent
```

Chạy giao diện:

```bash
streamlit run app.py
```

Các nội dung cần kiểm tra:

- PDF được tải lên và đọc thành công.
- Số trang và văn bản được trích xuất.
- Agent lựa chọn công cụ phù hợp với câu hỏi.
- Gemini tạo câu trả lời dựa trên nội dung tài liệu.
- Giao diện hiển thị kết quả.

## 9. Giới hạn hiện tại

- Phiên bản hiện tại tập trung vào PDF có lớp văn bản; PDF scan có thể
  cần bổ sung OCR.
- Chất lượng câu trả lời phụ thuộc vào nội dung PDF, cấu hình model và
  dịch vụ Gemini API.
- Chưa triển khai lịch sử hội thoại lâu dài, quản lý tài khoản hoặc cơ
  sở dữ liệu.
- Chưa có cơ chế trích dẫn nguồn theo đoạn và số trang một cách đầy
  đủ.
- Ứng dụng hiện được thiết kế để chạy cục bộ.

## 10. Hướng phát triển

- Bổ sung trích dẫn đoạn văn và số trang làm căn cứ cho câu trả lời.
- Hỗ trợ nhiều tài liệu PDF trong cùng một phiên làm việc.
- Lưu lịch sử hội thoại.
- Bổ sung OCR cho tài liệu PDF dạng ảnh.
- Tăng cường kiểm thử và xử lý lỗi khi Gemini API không khả dụng.

## 11. Tác giả

- Sinh viên: Đinh Gia Bảo
- Dự án:AI Document Agent
- **Nhiệm vụ:** Nhiệm vụ 15 -- Agentic AI

---

_Lưu ý: Tên model trong file `.env` cần được cấu hình theo model hiện
được tài khoản Gemini API hỗ trợ. Không đưa API key thật hoặc tài liệu
riêng tư vào repository công khai._
