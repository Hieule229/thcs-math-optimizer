import streamlit as st
import base64
import os

# 1. Cấu hình tiêu đề tab trình duyệt và cấu hình giao diện luôn mở rộng
st.set_page_config(page_title="THCS Math Optimizer", page_icon="🧮", layout="wide")

# Hàm mã hóa ảnh sang Base64 để nhúng thẳng vào CSS
def get_base64_image(image_path):
    if os.path.exists(image_path):
        with open(image_path, "rb") as img_file:
            return base64.b64encode(img_file.read()).decode()
    return ""

# Mã hóa 2 file ảnh nền bạn đã lưu trong thư mục (Đảm bảo đúng đuôi .jpg thực tế)
bg_euler_base64 = get_base64_image("bg_euler.jpg")
bg_geometry1_base64 = get_base64_image("bg_geometry1.jpg")

# 2. Tiêu đề chính hiển thị trên trang web
st.title("The THCS Math Optimizer - Nền tảng tối ưu hóa Toán THCS")
st.write("Nền tảng được tạo bởi Lê Trung Hiếu")

# 3. Tạo thanh điều hướng (Sidebar) bên trái màn hình
chuyen_muc = st.sidebar.selectbox(
    "Chọn chuyên mục học tập:",
    ["Trang chủ", "Hành trang ôn thi HSG", "Bí kíp Máy tính cầm tay (MTCT)", "Trợ lý AI Toán học", "Không gian Chia sẻ Tri thức"]
)

# Hàm tiện ích xử lý việc lưu file và hiển thị trực tiếp lên trình duyệt
def xu_ly_va_hien_thi_file(khoi_chua_file):
    file_upload = st.file_uploader(f"Đóng góp tài liệu của bạn (PDF, PNG, JPG) tại {khoi_chua_file}:", type=["pdf", "png", "jpg"], key=f"upload_{khoi_chua_file}")
    
    if file_upload is not None:
        folder_luu_tru = "tai_lieu_dong_gop"
        if not os.path.exists(folder_luu_tru):
            os.makedirs(folder_luu_tru)
        
        duong_dan_file = os.path.join(folder_luu_tru, file_upload.name)
        with open(duong_dan_file, "wb") as f:
            f.write(file_upload.getbuffer())
            
        st.success(f"🎉 Đã lưu file thành công vào hệ thống: {folder_luu_tru}/{file_upload.name}")
        
        st.markdown("### 📄 Xem trước tài liệu trực tuyến:")
        duoi_file = file_upload.name.split(".")[-1].lower()
        
        if duoi_file in ["png", "jpg", "jpeg"]:
            st.image(duong_dan_file, caption=f"Ảnh: {file_upload.name}", use_container_width=True)
        elif duoi_file == "pdf":
            with open(duong_dan_file, "rb") as pdf_file:
                base64_pdf = base64.b64encode(pdf_file.read()).decode('utf-8')
            pdf_display = f'<iframe src="data:application/pdf;base64,{base64_pdf}" width="100%" height="600" type="application/pdf"></iframe>'
            st.markdown(pdf_display, unsafe_allow_html=True)

# 4. Xử lý logic hiển thị nội dung theo từng mục bấm
if chuyen_muc == "Trang chủ":
    # Chọn ảnh hình học làm nền (bg_geometry.jpg)
    chosen_bg = bg_geometry1_base64 if bg_geometry1_base64 else bg_euler_base64

    # --- PHẦN CSS TÙY CHỈNH NÂNG CAO (NỀN TOÁN HỌC NGHỆ THUẬT HD & BENTO) ---
    st.markdown(f"""
        <style>
        .stApp {{
            background-image: url("data:image/jpeg;base64,{chosen_bg}");
            background-size: cover;
            background-repeat: no-repeat;
            background-attachment: fixed;
            background-position: center;
        }}
        .stApp::before {{
            content: "";
            position: absolute;
            top: 0; left: 0; width: 100%; height: 100%;
            background-color: rgba(10, 15, 30, 0.65);
            backdrop-filter: blur(4px);
            z-index: -1;
        }}
        .bento-card {{
            background-color: rgba(20, 25, 35, 0.85);
            border-radius: 20px;
            padding: 25px;
            border: 1px solid rgba(0, 255, 136, 0.2);
            transition: all 0.3s cubic-bezier(0.25, 0.8, 0.25, 1);
            height: 100%;
            color: white;
        }}
        .bento-card:hover {{
            border-color: #00ff88;
            transform: translateY(-5px);
            box-shadow: 0 10px 25px rgba(0, 255, 136, 0.2);
        }}
        .bento-title {{
            color: #00ff88;
            font-size: 24px;
            font-weight: bold;
            margin-bottom: 10px;
        }}
        .bento-desc {{
            color: #cbd5e1;
            font-size: 16px;
        }}
        </style>
    """, unsafe_allow_html=True)

    st.markdown("<h2 style='text-align: center; color: #00ff88; margin-top: 20px;'>CHÀO MỪNG ĐẾN VỚI LỚP HỌC TOÁN TỐI ƯU</h2>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center; font-size: 18px; color: #aaa;'>Nơi Toán học không chỉ là những con số, mà là một nghệ thuật tư duy.</p>", unsafe_allow_html=True)
    st.write("---")

    # --- PHẦN BENTO GRID ---
    col1, col2 = st.columns([2, 1])

    with col1:
        html_khong_gian = """
            <div class="bento-card">
                <div class="bento-title">Không gian Chia sẻ Tri thức</div>
                <p class="bento-desc">
                    Đây là nơi dành cho bạn! Hãy tải lên những <b>chuyên đề tự soạn</b>, những <b>cách giải độc đáo</b> 
                    hoặc những sơ đồ tư duy toán học sáng tạo. Cùng nhau, chúng ta xây dựng một kho tàng toán học mở.
                </p>
                <p style='color: #00ff88; font-weight: bold; margin-top: 10px;'>Đã có 128 tài liệu được chia sẻ tuần này!</p>
            </div>
        """
        st.markdown(html_khong_gian, unsafe_allow_html=True)
        
    with col2:
        html_tro_ly = """
            <div class="bento-card">
                <div class="bento-title">Trợ lý AI</div>
                <p class="bento-desc">Gặp khó với một bài hình học hay đại số phức tạp? Trợ lý AI luôn sẵn sàng hỗ trợ gợi ý hướng giải quyết bài toán 24/7.</p>
            </div>
        """
        st.markdown(html_tro_ly, unsafe_allow_html=True)

    st.write("") 

    c1, c2, c3 = st.columns(3)

    with c1:
        html_hsg = """
            <div class="bento-card">
                <div class="bento-title">HSG Prep</div>
                <p class="bento-desc">Chinh phục các kỳ thi học sinh giỏi, thi chuyên với lộ trình các chuyên đề chuyên sâu.</p>
            </div>
        """
        st.markdown(html_hsg, unsafe_allow_html=True)

    with c2:
        html_casio = """
            <div class="bento-card">
                <div class="bento-title">Casio Tips</div>
                <p class="bento-desc">Làm chủ Máy tính cầm tay để tối ưu tối đa tốc độ làm bài và kiểm tra đáp số.</p>
            </div>
        """
        st.markdown(html_casio, unsafe_allow_html=True)

    with c3:
        html_art = """
            <div class="bento-card">
                <div class="bento-title">Math Art</div>
                <p class="bento-desc">Khám phá vẻ đẹp bất tận của hình học sơ cấp và tính đối xứng trong Toán học.</p>
            </div>
        """
        st.markdown(html_art, unsafe_allow_html=True)

elif chuyen_muc == "Hành trang ôn thi HSG":
    st.subheader("🏆 Chuyên đề Luyện thi Học sinh giỏi")
    st.write("Các chuyên đề trọng tâm trong chương trình Toán THCS.")
    
    with st.expander("📘 HỆ PHƯƠNG TRÌNH BẬC NHẤT HAI ẨN", expanded=True):
        col_co_ban, col_nang_cao = st.columns(2)
        with col_co_ban:
            if st.button("🌱 Kiến thức Cơ bản", use_container_width=True):
                st.session_state.level = "co_ban"
        with col_nang_cao:
            if st.button("🔥 Luyện thi Nâng cao", use_container_width=True):
                st.session_state.level = "nang_cao"

    if "level" in st.session_state:
        st.markdown("---")
        if st.session_state.level == "co_ban":
            st.markdown("### 📚 Nội dung Kiến thức Cơ bản")
            st.write("HỆ PHƯƠNG TRÌNH BẬC NHẤT HAI ẨN CÓ DẠNG:")
            st.latex(r"\begin{cases} ax + by = c \\ a_1x + b_1y = c_1 \end{cases}")
            
            html_co_ban_text = """
            - <b>Nghiệm của hệ phương trình:</b> Là cặp số (x0, y0) khi cặp số đó thỏa mãn cả hai phương trình trong hệ.
            - <b>Hệ vô nghiệm:</b> Nếu không có giá trị nào thỏa mãn thì hệ phương trình vô nghiệm.
            - <b>Hệ có vô số nghiệm:</b> Nếu hai phương trình tương đương với nhau.
            <br><br>
            <b>CÁC PHƯƠNG PHÁP GIẢI HỆ PHƯƠNG TRÌNH BẬC NHẤT HAI ẨN:</b>
            <br>
            - Phương pháp thế.<br>
            - Phương pháp cộng đại số.
            """
            st.markdown(html_co_ban_text, unsafe_allow_html=True)
            
        elif st.session_state.level == "nang_cao":
            st.markdown("### 🔥 Nội dung Luyện thi Nâng cao")
            st.write("Các dạng toán Hệ phương trình chứa tham số m, hệ đối xứng loại I, loại II và các kỹ thuật biến đổi nâng cao.")
            
        if st.button("❌ Đóng nội dung"):
            del st.session_state.level
            st.rerun()

elif chuyen_muc == "Bí kíp Máy tính cầm tay (MTCT)":
    st.subheader("⚡ Tối ưu hóa tốc độ với Casio")
    st.write("Các mẹo dùng tính năng Table, SOLVE để xử lý nhanh trắc nghiệm và kiểm tra đáp số.")

elif chuyen_muc == "Trợ lý AI Toán học":
    st.subheader("🤖 Trợ lý AI thông minh")
    cau_hoi = st.text_input("Nhập bài toán bạn đang gặp khó khăn vào đây:")
    if cau_hoi:
        st.success(f"Hệ thống ghi nhận câu hỏi: {cau_hoi}")

elif chuyen_muc == "Không gian Chia sẻ Tri thức":
    st.subheader("📚 Không gian Chia sẻ Tri thức")
    st.write("Đây là nơi dành cho bạn! Hãy tải lên những chuyên đề tự soạn, những cách giải độc đáo hoặc những sơ đồ tư duy toán học sáng tạo. Cùng nhau, chúng ta xây dựng một kho tàng toán học mở.")
    st.markdown("<p style='color: #00ff88; font-weight: bold; margin-top: 10px;'>Đã có 128 tài liệu được chia sẻ tuần này!</p>", unsafe_allow_html=True)
    st.write("---")
    # Gọi hàm hiển thị uploader tại trang chuyên mục riêng biệt này
    xu_ly_va_hien_thi_file("Chuyen_Muc_Rieng")