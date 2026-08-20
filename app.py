import streamlit as st
import numpy as np
import cv2
from PIL import Image
from drug_data import check_interaction, match_drug_name

# إعداد الصفحة
st.set_page_config(page_title="DrugGuard | حارس الدواء", page_icon="🛡️", layout="centered")

def extract_text_from_image(image):
    """تحميل قارئ الصور فقط عند رفع صورة لتسريع فتح الموقع فوراً"""
    import easyocr
    reader = easyocr.Reader(['en'], gpu=False)
    img_array = np.array(image)
    gray = cv2.cvtColor(img_array, cv2.COLOR_RGB2GRAY)
    processed = cv2.adaptiveThreshold(gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY, 11, 2)
    results = reader.readtext(processed)
    
    extracted_words = [text[1] for text in results]
    full_text = " ".join(extracted_words)
    return match_drug_name(full_text)

# الواجهة الرئيسية
st.markdown("<h1 style='text-align: center; color: #1E88E5;'>🛡️ DrugGuard | حارس الدواء</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; font-size: 16px;'>نظام الذكاء الاصطناعي لتحليل وفحص التداخلات الدوائية بالصور والنصوص</p>", unsafe_allow_html=True)
st.markdown("---")

col1, col2 = st.columns(2)

with col1:
    st.subheader("💊 الدواء الأول")
    drug_name_1 = st.text_input("اسم الدواء (مثال: Aspirin)", key="d1")
    img_1 = st.file_uploader("ارفع صورة علبة الدواء الأول", type=["jpg", "png", "jpeg"], key="img1")
    if img_1:
        with st.spinner("جاري قراءة وتحليل الصورة بالذكاء الاصطناعي..."):
            img_pil = Image.open(img_1)
            st.image(img_pil, width=150)
            extracted = extract_text_from_image(img_pil)
            if extracted:
                drug_name_1 = extracted
                st.success(f"تم التعرف: {drug_name_1}")

with col2:
    st.subheader("💊 الدواء الثاني")
    drug_name_2 = st.text_input("اسم الدواء (مثال: Ibuprofen)", key="d2")
    img_2 = st.file_uploader("ارفع صورة علبة الدواء الثاني", type=["jpg", "png", "jpeg"], key="img2")
    if img_2:
        with st.spinner("جاري قراءة وتحليل الصورة بالذكاء الاصطناعي..."):
            img_pil = Image.open(img_2)
            st.image(img_pil, width=150)
            extracted = extract_text_from_image(img_pil)
            if extracted:
                drug_name_2 = extracted
                st.success(f"تم التعرف: {drug_name_2}")

st.markdown("---")

if st.button("🔍 فحص أمان التداخل الدوائي", use_container_width=True):
    if not drug_name_1 or not drug_name_2:
        st.warning("يرجى إدخال اسم الدواءين أو رفع صورهما لبدء الفحص.")
    else:
        severity, report = check_interaction(drug_name_1, drug_name_2)
        
        if "خطر" in severity or "تحذير" in severity:
            st.error(f"⚠️ **مستوى التنبيه:** {severity}")
        else:
            st.success(f"✅ **مستوى التنبيه:** {severity}")
            
        st.info(f"📋 **تقرير الفحص:** {report}")