import streamlit as st
import requests
import base64

# -------------------------------
# 🎨 Custom CSS for Professional Design
# -------------------------------
st.set_page_config(
    page_title="CellTech Pro - Price Intelligence",
    page_icon="📱",
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.markdown("""
<style>
    /* Main background gradient */
    .stApp {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    }
    
    /* Hide Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* Custom header styling */
    .main-header {
        background: linear-gradient(135deg, #1e3c72 0%, #2a5298 100%);
        padding: 2rem;
        border-radius: 15px;
        margin-bottom: 2rem;
        box-shadow: 0 10px 30px rgba(0,0,0,0.3);
        text-align: center;
    }
    
    .main-header h1 {
        color: white;
        font-size: 3rem;
        font-weight: 700;
        margin: 0;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.2);
    }
    
    .main-header p {
        color: #e0e7ff;
        font-size: 1.2rem;
        margin-top: 0.5rem;
    }
    
    /* Input container cards */
    .input-card {
        background: white;
        padding: 2rem;
        border-radius: 15px;
        box-shadow: 0 8px 25px rgba(0,0,0,0.15);
        margin-bottom: 1.5rem;
    }
    
    .card-title {
        color: #1e3c72;
        font-size: 1.5rem;
        font-weight: 600;
        margin-bottom: 1.5rem;
        border-bottom: 3px solid #667eea;
        padding-bottom: 0.5rem;
    }
    
    /* Custom input styling */
    .stNumberInput > div > div > input,
    .stSelectbox > div > div > select {
        border-radius: 8px;
        border: 2px solid #e0e7ff;
        padding: 0.75rem;
        font-size: 1rem;
        transition: all 0.3s ease;
    }
    
    .stNumberInput > div > div > input:focus,
    .stSelectbox > div > div > select:focus {
        border-color: #667eea;
        box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
    }
    
    /* Label styling */
    .stNumberInput > label,
    .stSelectbox > label {
        color: #1e3c72;
        font-weight: 600;
        font-size: 1rem;
        margin-bottom: 0.5rem;
    }
    
    /* Button styling */
    .stButton > button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        font-size: 1.3rem;
        font-weight: 600;
        padding: 1rem 3rem;
        border-radius: 50px;
        border: none;
        box-shadow: 0 8px 20px rgba(102, 126, 234, 0.4);
        transition: all 0.3s ease;
        margin-top: 2rem;
    }
    
    .stButton > button:hover {
        transform: translateY(-3px);
        box-shadow: 0 12px 30px rgba(102, 126, 234, 0.6);
    }
    
    /* Success/Error message styling */
    .stSuccess {
        background: linear-gradient(135deg, #11998e 0%, #38ef7d 100%);
        color: white;
        padding: 2rem;
        border-radius: 15px;
        font-size: 1.5rem;
        font-weight: 600;
        text-align: center;
        box-shadow: 0 8px 25px rgba(17, 153, 142, 0.3);
    }
    
    .stError {
        background: linear-gradient(135deg, #eb3349 0%, #f45c43 100%);
        color: white;
        padding: 1.5rem;
        border-radius: 15px;
        box-shadow: 0 8px 25px rgba(235, 51, 73, 0.3);
    }
    
    /* Spinner styling */
    .stSpinner > div {
        border-top-color: #667eea !important;
    }
    
    /* Column spacing */
    [data-testid="column"] {
        padding: 0 1rem;
    }
    
    /* Info box */
    .info-box {
        background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
        color: white;
        padding: 1.5rem;
        border-radius: 15px;
        margin-bottom: 2rem;
        text-align: center;
        box-shadow: 0 8px 25px rgba(240, 147, 251, 0.3);
    }
    
    /* Prediction Result Styles */
    .prediction-container {
        margin: 3rem auto;
        padding: 3rem;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border-radius: 20px;
        box-shadow: 0 20px 50px rgba(102, 126, 234, 0.5);
        text-align: center;
        max-width: 800px;
        border: 3px solid rgba(255, 255, 255, 0.2);
        animation: slideIn 0.6s ease-out;
    }
    
    .prediction-title {
        color: white;
        font-size: 2rem;
        font-weight: 700;
        margin-bottom: 1.5rem;
        text-transform: uppercase;
        letter-spacing: 2px;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
    }
    
    .prediction-value {
        background: linear-gradient(135deg, #ffffff 0%, #f8f9fa 100%);
        color: #667eea;
        font-size: 3.5rem;
        font-weight: 900;
        padding: 2rem 3rem;
        border-radius: 15px;
        margin: 2rem 0;
        box-shadow: 0 15px 40px rgba(0, 0, 0, 0.3);
        display: inline-block;
        min-width: 500px;
        border: 4px solid rgba(102, 126, 234, 0.3);
        animation: glow 2s ease-in-out infinite alternate;
    }
    
    .prediction-subtitle {
        color: white;
        font-size: 1.3rem;
        margin-top: 1rem;
        opacity: 0.95;
        font-weight: 500;
    }
    
    @keyframes slideIn {
        from {
            opacity: 0;
            transform: translateY(-40px) scale(0.9);
        }
        to {
            opacity: 1;
            transform: translateY(0) scale(1);
        }
    }
    
    @keyframes glow {
        from {
            box-shadow: 0 15px 40px rgba(0, 0, 0, 0.3),
                       0 0 20px rgba(102, 126, 234, 0.5);
        }
        to {
            box-shadow: 0 15px 40px rgba(0, 0, 0, 0.3),
                       0 0 30px rgba(102, 126, 234, 0.8);
        }
    }
</style>
""", unsafe_allow_html=True)

# -------------------------------
# 📱 App Header
# -------------------------------
st.markdown("""
<div class="main-header">
    <h1>📱 Cellphone Range Classifier Pro</h1>
    <p>Advanced Price Intelligence Platform</p>
</div>
""", unsafe_allow_html=True)

# API Configuration
API_URL = "http://127.0.0.1:8000/predict"

# Info banner
st.markdown("""
<div class="info-box">
    💡 Enter detailed specifications to get accurate price range predictions powered by machine learning
</div>
""", unsafe_allow_html=True)

# -------------------------------
# 🧩 Helper Function
# -------------------------------
def encode_binary(option: str) -> int:
    """Convert 'Has'/'Not' to binary (1/0)."""
    return 1 if option == "Has" else 0

# -------------------------------
# 📋 Input Sections with Cards
# -------------------------------

# Performance Specifications
st.markdown('<div class="input-card"><div class="card-title">⚡ Performance Specifications</div>', unsafe_allow_html=True)
col1, col2, col3 = st.columns(3)

with col1:
    battery_power = st.number_input("🔋 Battery Power (mAh)", 500, 5000, 1500)
    clock_speed = st.number_input("⚙️ Clock Speed (GHz)", 0.5, 8.0, 2.5, step=0.1)
    n_cores = st.number_input("🧩 Processor Cores", 1, 8, 4)

with col2:
    ram = st.number_input("🧠 RAM (MB)", 250, 8000, 2000)
    int_memory = st.number_input("💾 Internal Memory (GB)", 2, 128, 32)
    talk_time = st.number_input("⏱️ Talk Time (hours)", 2, 30, 10)

with col3:
    four_g = st.selectbox("📡 4G Support", ["Has", "Not"])
    three_g = st.selectbox("📶 3G Support", ["Has", "Not"])
    wifi = st.selectbox("📡 WiFi", ["Has", "Not"])

st.markdown('</div>', unsafe_allow_html=True)

# Display & Camera
st.markdown('<div class="input-card"><div class="card-title">📸 Display & Camera</div>', unsafe_allow_html=True)
col4, col5, col6 = st.columns(3)

with col4:
    px_height = st.number_input("🖼️ Pixel Height", 225, 2000, 800)
    px_width = st.number_input("🖼️ Pixel Width", 500, 2000, 1200)

with col5:
    sc_h = st.number_input("📱 Screen Height (cm)", 5, 25, 12)
    sc_w = st.number_input("📏 Screen Width (cm)", 4, 20, 7)
    touch_screen = st.selectbox("🖐️ Touch Screen", ["Has", "Not"])

with col6:
    fc = st.number_input("🤳 Front Camera (MP)", 0, 20, 5)
    pc = st.number_input("📸 Primary Camera (MP)", 0, 50, 12)

st.markdown('</div>', unsafe_allow_html=True)

# Physical Attributes & Connectivity
st.markdown('<div class="input-card"><div class="card-title">📦 Physical & Connectivity</div>', unsafe_allow_html=True)
col7, col8, col9 = st.columns(3)

with col7:
    mobile_wt = st.number_input("⚖️ Weight (grams)", 60, 250, 120)
    m_dep = st.number_input("📏 Depth (cm)", 0.1, 1.0, 0.5, step=0.1)

with col8:
    blue = st.selectbox("🔵 Bluetooth", ["Has", "Not"])
    dual_sim = st.selectbox("📶 Dual SIM", ["Has", "Not"])

with col9:
    st.write("")  # Spacing

st.markdown('</div>', unsafe_allow_html=True)

# -------------------------------
# 🚀 Prediction Section
# -------------------------------
col_btn1, col_btn2, col_btn3 = st.columns([1, 2, 1])

with col_btn2:
    predict_button = st.button("🔮 Predict Price Range", use_container_width=True)

if predict_button:
    # Prepare input data
    input_data = {
        "battery_power": battery_power,
        "blue": blue,
        "clock_speed": clock_speed,
        "dual_sim": dual_sim,
        "fc": fc,
        "four_g": four_g,
        "int_memory": int_memory,
        "m_dep": m_dep,
        "mobile_wt": mobile_wt,
        "n_cores": n_cores,
        "pc": pc,
        "px_height": px_height,
        "px_width": px_width,
        "ram": ram,
        "sc_h": sc_h,
        "sc_w": sc_w,
        "talk_time": talk_time,
        "three_g": three_g,
        "touch_screen": touch_screen,
        "wifi": wifi
    }

    with st.spinner("🔄 Analyzing specifications and predicting price range..."):
        try:
            response = requests.post(API_URL, json=input_data)
            if response.status_code == 200:
                prediction = response.json().get("predicted_price_range", "Unknown")
                
                # Display result in a big styled box
                st.markdown(f"""
                <div class="prediction-container">
                    <div class="prediction-title">
                        🎯 PRICE PREDICTION RESULT
                    </div>
                    
                    
                    💰 {prediction}
                    
                    
                
                </div>
                """, unsafe_allow_html=True)
                
                # Add balloons for celebration
                st.balloons()
            else:
                st.error(f"⚠️ Server Error: Unable to get prediction (Status: {response.status_code})")
        except requests.exceptions.ConnectionError:
            st.error("🚫 Connection Error: Unable to reach the prediction server. Please ensure the API is running at " + API_URL)
        except Exception as e:
            st.error(f"🚫 Unexpected Error: {str(e)}")

# Footer
st.markdown("""
<div style="text-align: center; margin-top: 3rem; padding: 2rem; color: white;">
    <p style="font-size: 0.9rem; opacity: 0.8;">
        © 2025 CellTech Pro | Powered by Advanced Machine Learning
    </p>
</div>
""", unsafe_allow_html=True)