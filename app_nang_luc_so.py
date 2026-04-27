import streamlit as st
import google.generativeai as genai
from docx import Document
from io import BytesIO

# 1. CẤU HÌNH GIAO DIỆN & FIX MÀU SẮC TRIỆT ĐỂ
st.set_page_config(page_title="Trợ lý Khung năng lực số", page_icon="💻", layout="wide")

st.markdown("""
    <style>
    /* Nền chính */
    .stApp { background-color: #F8FAFC !important; }
    
    /* Ép tất cả các loại chữ về màu xanh Navy đậm để không bị trắng chữ */
    h1, h2, h3, h4, h5, h6, p, label, span, div.stMarkdown {
        color: #1E293B !important;
        font-family: 'Segoe UI', sans-serif;
    }
    
    /* Chỉnh màu cho các ô nhập liệu (Input) */
    input, textarea, div[data-baseweb="select"] > div {
        background-color: #FFFFFF !important;
        color: #1E293B !important;
        border: 1px solid #CBD5E1 !important;
    }
    
    /* Tùy chỉnh nút bấm */
    .stButton>button {
        background-color: #1E40AF !important;
        color: #FFFFFF !important;
        border-radius: 8px !important;
        padding: 10px 24px !important;
        font-weight: bold !important;
    }
    
    /* Chữ trong nút bấm phải luôn trắng */
    .stButton>button p { color: #FFFFFF !important; }
    </style>
    """, unsafe_allow_html=True)

# 2. HÀM TẠO FILE DOCX
def create_docx(content, title):
    doc = Document()
    doc.add_heading(f'KẾ HOẠCH TÍCH HỢP NĂNG LỰC SỐ - {title}', 0)
    # Chia nội dung theo dòng để đưa vào Paragraph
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
    st.error("Chưa tìm thấy API Key. Anh kiểm tra lại Secrets nhé!")
    st.stop()

model = genai.GenerativeModel('gemini-2.5-flash')

# 4. GIAO DIỆN CHÍNH
st.title("🚀 Trợ lý Khung Năng lực số (QĐ 3439)")
st.write("Căn cứ Thông tư 18, 02 và Quyết định 3439 của Bộ GD&ĐT")

col1, col2 = st.columns([1, 2])

with col1:
    st.subheader("📍 Thông tin bài dạy")
    ten_bai = st.text_input("Tên bài dạy môn Tin học:", placeholder="Ví dụ: Sử dụng phần mềm đồ họa")
    lop = st.selectbox("Khối lớp:", [f"Lớp {i}" for i in range(3, 13)])
    phu_luc = st.multiselect(
        "Tích hợp vào Phụ lục nào?",
        ["Phụ lục 1 (Kế hoạch năm)", "Phụ lục 2 (Kế hoạch khối)", "Phụ lục 3 (Thiết bị)", "Phụ lục 4 (Kế hoạch bài dạy)"],
        default=["Phụ lục 4 (Kế hoạch bài dạy)"]
    )

with col2:
    st.subheader("📝 Nội dung gợi ý tích hợp")
    if st.button("Tạo nội dung & File Word"):
        if not ten_bai:
            st.warning("Anh Hậu nhập tên bài giúp em nhé!")
        else:
            with st.spinner("Đang biên soạn nội dung chuẩn quy định..."):
                prompt = f"""
                Bạn là chuyên gia về Khung năng lực số giáo dục Việt Nam.
                Căn cứ QĐ 3439 (5 miền năng lực số), TT 18, TT 02 và Chương trình môn Tin học 2018.
                Hãy soạn thảo nội dung tích hợp cho: "{ten_bai}" - {lop}.
                Nội dung cần phù hợp để đưa vào: {', '.join(phu_luc)}.
                
                Cấu trúc trình bày:
                1. Mục tiêu năng lực số của học sinh (Chi tiết theo từng miền trong QĐ 3439).
                2. Năng lực số cần thiết của Giáo viên (Theo TT 18/2021).
                3. Hoạt động học tập cụ thể để rèn luyện năng lực số.
                4. Hình thức kiểm tra, đánh giá các biểu hiện năng lực số.
                
                Yêu cầu: Văn phong sư phạm chuẩn mực, rõ ràng.
                """
                
                response = model.generate_content(prompt)
                full_text = response.text
                
                st.markdown(full_text)
                
                # Tạo file Word để tải về
                docx_data = create_docx(full_text, ten_bai)
                st.download_button(
                    label="📥 Tải xuống file .docx (Bản Word)",
                    data=docx_data,
                    file_name=f"Tich_hop_Nang_luc_so_{ten_bai}.docx",
                    mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document"
                )

st.markdown("---")
st.caption("Ứng dụng hỗ trợ giáo viên thực hiện chuyển đổi số theo chuẩn Bộ Giáo dục.")
