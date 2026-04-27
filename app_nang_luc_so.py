import streamlit as st
import google.generativeai as genai
from docx import Document
from io import BytesIO

# 1. CẤU HÌNH GIAO DIỆN & FIX MÀU SẮC
st.set_page_config(page_title="Trợ lý Năng lực số Mã hóa", page_icon="💻", layout="wide")

st.markdown("""
    <style>
    .stApp { background-color: #F8FAFC !important; }
    h1, h2, h3, h4, p, label, span, div.stMarkdown {
        color: #1E293B !important;
        font-family: 'Segoe UI', sans-serif;
    }
    input, textarea, div[data-baseweb="select"] > div {
        background-color: #FFFFFF !important;
        color: #1E293B !important;
        border: 1px solid #CBD5E1 !important;
    }
    .stButton>button {
        background-color: #1E40AF !important;
        color: #FFFFFF !important;
        border-radius: 8px !important;
    }
    .stButton>button p { color: #FFFFFF !important; }
    </style>
    """, unsafe_allow_html=True)

# 2. HÀM TẠO FILE DOCX
def create_docx(content, title):
    doc = Document()
    doc.add_heading(f'KẾ HOẠCH TÍCH HỢP NĂNG LỰC SỐ - {title}', 0)
    for line in content.split('\n'):
        doc.add_paragraph(line)
    bio = BytesIO()
    doc.save(bio)
    return bio.getvalue()

# 3. KẾT NỐI API KEY
try:
    API_KEY = st.secrets["GEMINI_API_KEY"]
    genai.configure(api_key=API_KEY)
except:
    st.error("Chưa tìm thấy API Key trong Secrets!")
    st.stop()

model = genai.GenerativeModel('gemini-2.5-flash')

# 4. GIAO DIỆN CHÍNH
st.title("🚀 Trợ lý Mã hóa Năng lực số (QĐ 3439)")
st.write("Tự động mã hóa theo định dạng: [Miền].[Chỉ số].[Tiêu chuẩn][Ký tự]")

col1, col2 = st.columns([1, 2])

with col1:
    st.subheader("📍 Thông tin bài dạy")
    ten_bai = st.text_input("Tên bài dạy môn Tin học:", placeholder="Ví dụ: Thiết kế đồ họa cơ bản")
    lop_chon = st.selectbox("Khối lớp:", [f"Lớp {i}" for i in range(6, 13)])
    
    # Xác định mã TC dựa trên lớp
    lop_so = int(lop_chon.split(" ")[1])
    if 6 <= lop_so <= 7:
        ma_tc = "TC1"
        ghi_chu = "Hệ thống sẽ dùng mã TC1 (Dành cho lớp 6, 7)"
    elif 8 <= lop_so <= 9:
        ma_tc = "TC2"
        ghi_chu = "Hệ thống sẽ dùng mã TC2 (Dành cho lớp 8, 9)"
    else:
        ma_tc = "TC3"
        ghi_chu = "Hệ thống sẽ dùng mã TC3 (Dành cho THPT)"
    
    st.info(ghi_chu)

with col2:
    st.subheader("📝 Nội dung tích hợp mã hóa")
    if st.button("Tạo nội dung mã hóa & File Word"):
        if not ten_bai:
            st.warning("Anh Hậu nhập tên bài giúp em nhé!")
        else:
            with st.spinner("Đang mã hóa theo chuẩn QĐ 3439..."):
                prompt = f"""
                Bạn là chuyên gia về Khung năng lực số giáo dục. 
                Nhiệm vụ: Soạn thảo mục tiêu năng lực số cho bài "{ten_bai}" lớp {lop_so}.
                
                QUY TẮC MÃ HÓA BẮT BUỘC:
                - Không viết "Miền 1" hay "Miền 2".
                - Sử dụng định dạng mã hóa: [Số miền].[Số chỉ số].{ma_tc}[ký tự chữ cái].
                - Ví dụ bài lớp 7: 3.1.TC1a (Miền 3, chỉ số 1, Tiêu chuẩn 1, yêu cầu a).
                - Ví dụ bài lớp 8: 3.1.TC2b (Miền 3, chỉ số 1, Tiêu chuẩn 2, yêu cầu b).
                
                Nội dung cần trình bày:
                1. Danh mục các mã năng lực số học sinh đạt được (kèm giải thích ngắn gọn theo QĐ 3439).
                2. Năng lực số của Giáo viên (Theo TT 18/2021).
                3. Hoạt động dạy học cụ thể để đạt được mã năng lực trên.
                4. Cách ghi vào Phụ lục 4 môn Tin học.
                
                Văn phong: Sư phạm, chính xác, trình bày bảng hoặc danh sách rõ ràng.
                """
                
                response = model.generate_content(prompt)
                full_text = response.text
                st.markdown(full_text)
                
                docx_data = create_docx(full_text, ten_bai)
                st.download_button(
                    label="📥 Tải xuống bản Word (.docx)",
                    data=docx_data,
                    file_name=f"Tich_hop_Ma_hoa_{ten_bai}.docx",
                    mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document"
                )

st.markdown("---")
st.caption(f"Đang áp dụng chuẩn mã hóa {ma_tc} cho bài dạy của Anh Hậu.")
