import streamlit as st
import pandas as pd
import sqlite3

# إعداد قاعدة البيانات
conn = sqlite3.connect('data.db')
c = conn.cursor()
c.execute('CREATE TABLE IF NOT EXISTS clients (name TEXT, service TEXT, price REAL)')

st.title("💻 نظام إدارة الزبائن المصغر")

# خانات الإدخال
name = st.text_input("اسم الزبون")
service = st.text_input("الخدمة")
price = st.number_input("السعر")

if st.button("حفظ الزبون"):
    c.execute('INSERT INTO clients VALUES (?, ?, ?)', (name, service, price))
    conn.commit()
    st.success("تم الحفظ بنجاح!")

# عرض جدول البيانات
st.subheader("📋 قائمة الزبائن الحالية")
df = pd.read_sql('SELECT * FROM clients', conn)
st.table(df)
