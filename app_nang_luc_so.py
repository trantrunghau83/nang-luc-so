import streamlit as st
import google.generativeai as genai

# 1. CẤU HÌNH GIAO DIỆN CHUẨN SƯ PHẠM
st.set_page_config(page_title="Trợ lý Khung năng lực số", page_icon="💻", layout="wide")

st.markdown("""
    <style>
    .stApp { background-color: #F8FAFC; }
    h1, h2, h3 { color: #1E40AF !important; }
    .comp-box {
        background-color: #FFFFFF;
        padding: 20px;
        border-radius: 10px;
        border-left: 5px solid #3B82F6;
        margin-bottom: 10px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.05);
    }
    .stButton>button {
        background-color: #1E40AF !important;
        color: white !important;
        border-radius: 8px;
    }
    </style>
    """, unsafe_allow_html=True)

# 2. KẾT NỐI API KEY
try:
    API_KEY = st.secrets["GEMINI_API_KEY"]
    genai.configure(api_key=API_KEY)
except:
    st.error("Chưa kết nối được API Key. Anh kiểm tra Secrets trên Streamlit nhé!")
    st.stop()

model = genai.GenerativeModel('gemini-2.5-flash')

# 3. DỮ LIỆU KHUNG NĂNG LỰC (Tóm tắt từ 3439, TT18, TT02)
khung_3439 = {
    "Miền 1": "Năng lực thông tin và dữ liệu",
    "Miền 2": "Giao tiếp và hợp tác trong môi trường số",
    "Miền 3": "Sáng tạo nội dung số",
    "Miền 4": "An toàn và bảo mật số",
    "Miền 5": "Giải quyết vấn đề và học tập suốt đời"
}

# 4. GIAO DIỆN CHÍNH
st.title("🚀 Trợ lý Thiết kế Bài dạy môn Tin học")
st.subheader("Tích hợp Khung năng lực số (QĐ 3439, TT 18, TT 02)")

col1, col2 = st.columns([1, 2])

with col1:
    st.info("📌 Nhập thông tin bài dạy")
    ten_bai = st.text_input("Tên bài dạy:", placeholder="Ví dụ: Tìm kiếm thông tin trên Internet")
    lop = st.selectbox("Khối lớp:", [f"Lớp {i}" for i in range(3, 13)])
    thoi_luong = st.number_input("Thời lượng (tiết):", min_value=1, value=1)
    
    muc_tieu_tin = st.multiselect(
        "Năng lực đặc thù môn Tin học (CT 2018):",
        ["NLa: Sử dụng và quản lý các phương tiện CNTT", 
         "NLb: Ứng xử phù hợp trong môi trường số", 
         "NLc: Giải quyết vấn đề với sự trợ giúp của CNTT", 
         "NLd: Ứng dụng CNTT trong học tập và tự học", 
         "NLe: Hợp tác trong môi trường số"]
    )

with col2:
    st.success("🤖 Gợi ý Tích hợp cho Phụ lục 4")
    if st.button("Tạo nội dung tích hợp Năng lực số"):
        if ten_bai:
            with st.spinner("Đang phân tích văn bản pháp quy..."):
                prompt = f"""
                Bạn là chuyên gia giáo dục số, căn cứ vào:
                1. Quyết định 3439/QĐ-BGDĐT (Khung năng lực số giáo viên & học sinh).
                2. Thông tư 18/2021 & 02/2021 (Chuẩn nghề nghiệp GV về CNTT).
                3. Chương trình GDPT 2018 môn Tin học.
                
                Hãy soạn thảo nội dung tích hợp cho bài dạy: "{ten_bai}", {lop}.
                Yêu cầu trình bày để đưa vào Phụ lục 4 (Kế hoạch bài dạy) gồm:
                
                I. MỤC TIÊU NĂNG LỰC SỐ (Theo 3439):
                - Xác định các tiểu kỹ năng cụ thể học sinh sẽ đạt được bài này.
                
                II. NĂNG LỰC SỐ CỦA GIÁO VIÊN (Theo TT 18/2021):
                - GV cần thể hiện năng lực số gì để tổ chức dạy bài này hiệu quả?
                
                III. GỢI Ý HOẠT ĐỘNG TÍCH HỢP:
                - Thiết kế 1 hoạt động nhỏ giúp học sinh vừa học kiến thức Tin vừa rèn năng lực số theo khung 3439.
                
                IV. MA TRẬN ĐỐI CHIẾU:
                - Đối chiếu sự tương quan giữa Năng lực đặc thù môn Tin (NLa-NLe) và Miền năng lực số (Miền 1-5 của QĐ 3439).
                
                Văn phong: Trang trọng, đúng thuật ngữ sư phạm Việt Nam.
                """
                
                response = model.generate_content(prompt)
                st.markdown(response.text)
                
                # Nút tải xuống (giả lập văn bản)
                st.download_button("Tải nội dung (Text)", response.text, file_name=f"Tich_hop_{ten_bai}.txt")
        else:
            st.warning("Anh Hậu nhập tên bài trước nhé!")

# 5. TRA CỨU NHANH
with st.expander("📖 Tra cứu nhanh 5 Miền năng lực số (QĐ 3439)"):
    for m, nd in khung_3439.items():
        st.write(f"**{m}:** {nd}")