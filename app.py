import streamlit as st
from groq import Groq
from dotenv import load_dotenv
import os
from PIL import Image
import base64
from io import BytesIO
import datetime

# =======================
# Load Environment
# =======================
load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

client = Groq(api_key=GROQ_API_KEY)

# =======================
# Page Config
# =======================
st.set_page_config(
    page_title="StyleSense AI",
    page_icon="👗",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =======================
# Custom CSS Styling
# =======================
st.markdown("""
<style>
.main {
    background-color: #f9fafc;
}
.stButton>button {
    background-color: #111827;
    color: white;
    border-radius: 8px;
    padding: 0.6em 1.2em;
    font-weight: 600;
}
.stButton>button:hover {
    background-color: #374151;
}
.card {
    padding: 1.5rem;
    border-radius: 12px;
    background-color: white;
    box-shadow: 0 4px 14px rgba(0,0,0,0.05);
}
</style>
""", unsafe_allow_html=True)

# =======================
# Header
# =======================
st.title("✨ StyleSense")
st.subheader("Generative AI–Powered Fashion Recommendation System")

st.markdown("Get **personalized outfit recommendations**, styling guidance, and trend insights powered by AI.")

# =======================
# Sidebar
# =======================
st.sidebar.title("🎯 Personalization")

gender = st.sidebar.selectbox("Gender", ["Male", "Female", "Non-binary"])
age = st.sidebar.slider("Age", 15, 60, 25)
season = st.sidebar.selectbox("Season", ["Spring", "Summer", "Autumn", "Winter"])
occasion = st.sidebar.selectbox("Occasion", ["Casual", "Formal", "Party", "Office", "Date", "Wedding"])
style_preference = st.sidebar.text_input("Style Preference (e.g., minimalist, streetwear)")

temperature = st.sidebar.slider("Creativity Level", 0.1, 1.0, 0.7)

st.sidebar.markdown("---")
st.sidebar.markdown("💡 Powered by Groq LLaMA 3.1")

# =======================
# Wardrobe Memory
# =======================
if "wardrobe" not in st.session_state:
    st.session_state.wardrobe = []

st.markdown("### 👕 Your Wardrobe (Optional)")
new_item = st.text_input("Add clothing item to wardrobe")

if st.button("Add Item"):
    if new_item:
        st.session_state.wardrobe.append(new_item)

if st.session_state.wardrobe:
    st.write("Saved Items:", ", ".join(st.session_state.wardrobe))

# =======================
# Image Upload
# =======================
st.markdown("### 📸 Upload Your Outfit (Optional)")
uploaded_image = st.file_uploader("Upload an outfit image", type=["jpg", "png", "jpeg"])

def analyze_image_with_ai():
    return """
Analyze the outfit in a professional stylist tone:
- Describe the outfit
- Suggest improvements
- Suggest complementary accessories
- Rate the outfit (1-10)
"""

# =======================
# Generate AI Response
# =======================
def generate_recommendation():
    prompt = f"""
You are an elite AI fashion stylist.

User Profile:
Gender: {gender}
Age: {age}
Season: {season}
Occasion: {occasion}
Style Preference: {style_preference}
Wardrobe Items: {st.session_state.wardrobe}

Provide:
1. Complete outfit recommendation
2. Footwear suggestion
3. Accessories
4. Color palette reasoning
5. Trend relevance
6. Styling tips
7. Budget alternatives
    """

    completion = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}],
        temperature=temperature
    )

    return completion.choices[0].message.content

# =======================
# Main Layout
# =======================
col1, col2 = st.columns([2, 1])

with col1:
    st.markdown("### 🎨 Generate Outfit Recommendation")
    if st.button("Generate Style Recommendation"):
        with st.spinner("Creating your personalized style..."):
            response = generate_recommendation()
            st.markdown('<div class="card">', unsafe_allow_html=True)
            st.markdown(response)
            st.markdown('</div>', unsafe_allow_html=True)

            # Download Report
            report_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
            report_text = f"StyleSense AI Report\nGenerated on: {report_time}\n\n{response}"

            st.download_button(
                label="📥 Download Styling Report",
                data=report_text,
                file_name="stylesense_report.txt",
                mime="text/plain"
            )

with col2:
    if uploaded_image:
        image = Image.open(uploaded_image)
        st.image(image, caption="Uploaded Outfit", use_column_width=True)

        if st.button("Analyze Outfit"):
            with st.spinner("Analyzing your outfit..."):
                image_prompt = analyze_image_with_ai()
                completion = client.chat.completions.create(
                    model="llama-3.1-8b-instant",
                    messages=[{"role": "user", "content": image_prompt}],
                    temperature=temperature
                )

                st.markdown('<div class="card">', unsafe_allow_html=True)
                st.markdown(completion.choices[0].message.content)
                st.markdown('</div>', unsafe_allow_html=True)

# =======================
# Trend Insights Section
# =======================
st.markdown("---")
st.markdown("### 🔥 Current Fashion Trends")

if st.button("Get Trend Insights"):
    trend_prompt = f"""
Provide 2026 fashion trends for {season}.
Include:
- Trending colors
- Popular fabrics
- Celebrity-inspired styles
- Streetwear influence
- Runway highlights
    """

    completion = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": trend_prompt}],
        temperature=0.8
    )

    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown(completion.choices[0].message.content)
    st.markdown('</div>', unsafe_allow_html=True)

# =======================
# Footer
# =======================
st.markdown("---")
st.markdown("© 2026 StyleSense AI | Built with Streamlit & Groq")