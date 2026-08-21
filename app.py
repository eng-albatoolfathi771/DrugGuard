import streamlit as st
from PIL import Image

# إعداد الصفحة
st.set_page_config(
    page_title="DrugGuard AI",
    page_icon="💊",
    layout="centered"
)

# قاعدة بيانات مصغرة للتفاعلات الدوائية (يمكن توسيعها)
DRUG_INTERACTIONS = {
    ("aspirin", "ibuprofen"): {
        "severity": "تحذير ⚠️",
        "report": "يزيد تناول الأسبرين مع الإيبوبروفين من خطر حدوث نزيف وقرحة في المعدة، كما قد يقلل الإيبوبروفين من الفائدة الوقائية للأسبرين على القلب."
    },
    ("warfarin", "aspirin"): {
        "severity": "خطر 🛑",
        "report": "تفاعل خطير جداً! يزيد بشكل كبير من خطر النزيف الحاد. يجب تجنب هذا الجمع إلا تحت إشراف طبي صارم."
    },
    ("paracetamol", "panadol"): {
        "severity": "تحذير ⚠️",
        "report": "كلا الدواءين يحتويان على نفس المادة الفعالة (Paracetamol). قد يؤدي تناولهما معاً إلى جرعة زائدة وتسمم كبدي."
    },
    ("amoxicillin", "clavulanate"): {
        "severity": "آمن وموصى به ✅",
        "report": "تركيبة شائعة وفعالة (Augmentin) لعلاج الالتهابات البكتيرية."
    }
}

def check_interaction(drug1, drug2):
    d1 = drug1.strip().lower()
    d2 = drug2.strip().lower()
    
    # التحقق المباشر أو المعكوس
    res = DRUG_INTERACTIONS.get((d1, d2)) or DRUG_INTERACTIONS.get((d2, d1))
    
    if res:
        return res["severity"], res["report"]
    else:
        return "لا توجد تفاعلات مسجلة ℹ️", f"لم يتم العثور على تداخلات خطيرة مباشرة ومسجلة في قاعدة البيانات بين {drug1} و {drug2}. يرجى استشارة الصيدلي أو الطبيب دائماً."

# واجهة المستخدم
st.title("💊 DrugGuard AI")
st.caption("نظام الفحص الذكي للتعارض والتداخلات الدوائية")

st.markdown("---")

col1, col2 = st.columns(2)

with col1:
    st.subheader("💊 الدواء الأول")
    drug_name_1 = st.text_input("اسم الدواء الأول:", placeholder="مثال: Aspirin", key="d1")
    img_1 = st.file_uploader("ارفع صورة الدواء الأول", type=["jpg", "png", "jpeg"], key="img1")
    if img_1:
        img_pil1 = Image.open(img_1)
        st.image(img_pil1, width=150)
        st.caption("تم تحميل الصورة بنجاح")

with col2:
    st.subheader("💊 الدواء الثاني")
    drug_name_2 = st.text_input("اسم الدواء الثاني:", placeholder="مثال: Ibuprofen", key="d2")
    img_2 = st.file_uploader("ارفع صورة الدواء الثاني", type=["jpg", "png", "jpeg"], key="img2")
    if img_2:
        img_pil2 = Image.open(img_2)
        st.image(img_pil2, width=150)
        st.caption("تم تحميل الصورة بنجاح")

st.markdown("---")

if st.button("🔍 فحص أمان التداخل الدوائي", use_container_width=True):
    if not drug_name_1 or not drug_name_2:
        st.warning("⚠️ يرجى كتابة اسم الدواء الأول والثاني في الحقول المخصصة أعلاه لبدء الفحص.")
    else:
        severity, report = check_interaction(drug_name_1, drug_name_2)
        
        if "خطر" in severity or "تحذير" in severity:
            st.error(f"**مستوى التنبيه:** {severity}")
        else:
            st.success(f"**مستوى التنبيه:** {severity}")
            
        st.info(f"**تقرير الفحص:** {report}")
