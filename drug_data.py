import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# قاعدة بيانات التفاعلات الدوائية
DRUG_INTERACTIONS = [
    {
        "drug_a": "aspirin",
        "drug_b": "ibuprofen",
        "severity": "متوسط الخطورة",
        "message": "قد يزيد الجمع بينهما من خطر تهيج المعدة أو النزيف المعوي. يُفضل استشارة الطبيب."
    },
    {
        "drug_a": "paracetamol",
        "drug_b": "panadol",
        "severity": "تحذير جرعة زائدة",
        "message": "كلا الدواءين يحتويان على نفس المادة الفعالة (الباراسيتامول). لا تأخذهما معًا لتجنب سمية الكبد."
    },
    {
        "drug_a": "amoxicillin",
        "drug_b": "panadol",
        "severity": "آمن",
        "message": "هذان الدواءان آمنان معًا بشكل عام. احرص على شرب كمية كافية من الماء بعد المضاد الحيوي."
    },
    {
        "drug_a": "metformin",
        "drug_b": "contrast dye",
        "severity": "عالي الخطورة",
        "message": "تداخل خطير قد يؤثر على وظائف الكلى. يجب إيقاف الميتفورمين مؤقتًا تحت إشراف طبي."
    }
]

KNOWN_DRUGS = ["aspirin", "ibuprofen", "paracetamol", "panadol", "amoxicillin", "metformin", "augmentin", "cataflam"]

def match_drug_name(input_text):
    """مطابقة الاسم المدخل مع أقرب دواء معروف"""
    if not input_text:
        return None
    vectorizer = TfidfVectorizer(analyzer='char_wb', ngram_range=(2, 4))
    all_texts = KNOWN_DRUGS + [input_text.lower().strip()]
    tfidf_matrix = vectorizer.fit_transform(all_texts)
    similarities = cosine_similarity(tfidf_matrix[-1], tfidf_matrix[:-1])[0]
    best_match_idx = similarities.argmax()
    
    if similarities[best_match_idx] > 0.4:
        return KNOWN_DRUGS[best_match_idx]
    return input_text.lower().strip()

def check_interaction(drug1, drug2):
    """فحص وجود تداخل دوائي بين مركبين"""
    d1 = match_drug_name(drug1)
    d2 = match_drug_name(drug2)
    
    for item in DRUG_INTERACTIONS:
        pair = {item["drug_a"], item["drug_b"]}
        if {d1, d2} == pair:
            return item["severity"], item["message"]
            
    return "آمن وغير مسجل تعارض", "لم يتم العثور على تداخل خطير مباشر في قاعدة البيانات. التزم بالجرعات المحددة واشرب الماء بانتظام."