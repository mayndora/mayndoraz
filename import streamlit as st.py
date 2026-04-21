import streamlit as st

# إعداد الصفحة
st.set_page_config(page_title="Z for Art | Mayndora", page_icon="🎨", layout="wide")

st.title("🎨 Z for Art - Digital Wall Art")
st.write("تسوقي أجمل اللوحات الجدارية الرقمية وحمليها فوراً.")
st.write("---")

# عرض اللوحات
col1, col2 = st.columns(2)

with col1:
    st.image("art1.jpg", use_container_width=True)
    st.subheader("لوحة الهدوء - Blue Abstract")
    st.write("**السعر: 10$**")
    # ضعي رابط منتجكِ من Payhip هنا بدلاً من الرابط التجريبي
    payhip_link1 = "https://payhip.com/b/XXXX" 
    st.link_button("شراء وتحميل الآن 📥", payhip_link1)

with col2:
    st.image("art2.jpg", use_container_width=True)
    st.subheader("لوحة الشروق - Golden Sunset")
    st.write("**السعر: 12$**")
    # ضعي رابط منتجكِ الثاني من Payhip هنا
    payhip_link2 = "https://payhip.com/b/YYYY"
    st.link_button("شراء وتحميل الآن 📥", payhip_link2)

st.write("---")
st.info("جميع اللوحات رقمية بجودة عالية جاهزة للطباعة.")