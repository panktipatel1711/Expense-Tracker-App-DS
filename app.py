import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from src.data_processor import generate_synthetic_data, get_summary_stats, save_summary_report

# 1. Page Configuration
st.set_page_config(page_title="FinTrack Pro | Analytics", layout="wide", page_icon="📈")

# 2. Professional UI Styling (Glassmorphism & Gradients)
st.markdown("""
    <style>
    /* Background setup */
    .main {
        background-color: #0f172a;
        color: #f8fafc;
    }
    
    /* Sidebar styling */
    section[data-testid="stSidebar"] {
        background-color: #1e293b !important;
        border-right: 1px solid #334155;
    }

    /* Metric Card Styling - Dark Gradient Look */
    div[data-testid="stMetric"] {
        background: linear-gradient(135deg, #1e293b 0%, #0f172a 100%);
        border: 1px solid #334155;
        padding: 25px !important;
        border-radius: 20px;
        box-shadow: 0 10px 25px rgba(0,0,0,0.4);
        transition: all 0.3s ease;
    }
    
    div[data-testid="stMetric"]:hover {
        transform: translateY(-8px);
        border-color: #38bdf8;
        box-shadow: 0 15px 30px rgba(56, 189, 248, 0.2);
    }

    /* Metric Text Colors */
    div[data-testid="stMetricLabel"] > div {
        color: #94a3b8 !important;
        font-size: 16px !important;
        text-transform: uppercase;
        letter-spacing: 1px;
    }

    div[data-testid="stMetricValue"] > div {
        color: #ffffff !important;
        font-size: 32px !important;
        font-weight: 700 !important;
    }

    /* Hide redundant elements */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    </style>
    """, unsafe_allow_html=True)

# 3. Sidebar Setup
st.sidebar.title("🛠️ Control Panel")
st.sidebar.markdown("---")

# Data Initialization
if 'df' not in st.session_state:
    st.session_state.df = generate_synthetic_data(n=800)

df = st.session_state.df

# Advanced Filters
st.sidebar.subheader("📅 Date Range")
start_date = st.sidebar.date_input("Start Date", df['Date'].min())
end_date = st.sidebar.date_input("End Date", df['Date'].max())

st.sidebar.subheader("📂 Categories")
selected_cats = st.sidebar.multiselect("Select Categories", options=df['Category'].unique(), default=df['Category'].unique())

# Filtering logic
mask = (df['Date'].dt.date >= start_date) & (df['Date'].dt.date <= end_date) & (df['Category'].isin(selected_cats))
filtered_df = df.loc[mask]

# 4. Main Title Section
st.title("🛡️ FinTrack: Business Intelligence Dashboard")
st.write(f"Showing analytical data from **{start_date}** to **{end_date}**")
st.markdown("---")

# 5. Professional Metric Cards (The "Non-White" Boxes)
total, avg, top_cat = get_summary_stats(filtered_df)

col1, col2, col3 = st.columns(3)
with col1:
    st.metric(label="Total Expenditure", value=f"₹{total:,.0f}")
with col2:
    st.metric(label="Avg Monthly Spend", value=f"₹{avg:,.0f}")
with col3:
    st.metric(label="Peak Category", value=top_cat)

st.markdown("<br>", unsafe_allow_html=True)

# 6. Visual Analytics Section
col4, col5 = st.columns([1.2, 0.8])

with col4:
    st.subheader("📊 Spend Analysis by Category")
    fig, ax = plt.subplots(figsize=(10, 5))
    plt.style.use('dark_background')
    cat_data = filtered_df.groupby('Category')['Amount'].sum().sort_values(ascending=False)
    
    # Modern Bar Plot
    sns.barplot(x=cat_data.index, y=cat_data.values, palette="Blues_d", ax=ax)
    ax.set_facecolor('#0f172a')
    fig.patch.set_facecolor('#0f172a')
    plt.xticks(rotation=45, color='white')
    plt.yticks(color='white')
    st.pyplot(fig)

with col5:
    st.subheader("🍕 Budget Allocation")
    fig2, ax2 = plt.subplots()
    fig2.patch.set_facecolor('#0f172a')
    pie_data = filtered_df.groupby('Category')['Amount'].sum()
    plt.pie(pie_data, labels=pie_data.index, autopct='%1.1f%%', startangle=140, 
            colors=sns.color_palette("coolwarm"), textprops={'color':"w"})
    st.pyplot(fig2)

st.markdown("---")

# 7. Data Inventory & Reports
col6, col7 = st.columns([2, 1])

with col6:
    st.subheader("📜 Recent Transaction Logs")
    # Styling the dataframe to look dark and professional
    st.dataframe(filtered_df.sort_values(by='Date', ascending=False).head(10), use_container_width=True)

with col7:
    st.subheader("📥 Action Center")
    # CSV Export
    csv_data = filtered_df.to_csv(index=False).encode('utf-8')
    st.download_button(
        label="🚀 Export Full Dataset (CSV)",
        data=csv_data,
        file_name='fintrack_export.csv',
        mime='text/csv',
        use_container_width=True
    )
    
    # Report Generation
    if st.button("📄 Generate Internal Audit Report", use_container_width=True):
        save_summary_report(filtered_df)
        st.toast("Report generated in /output folder!", icon='✅')

# Footer
st.markdown("---")
st.markdown("<center>FinTrack Pro v2.0 | Data-Driven Personal Finance System</center>", unsafe_allow_html=True)