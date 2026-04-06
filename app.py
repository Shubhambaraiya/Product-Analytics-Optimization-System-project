import streamlit as st
import pandas as pd
import plotly.express as px

# -------------------- LOAD DATA --------------------
@st.cache_data
def load_data():
    try:
        df = pd.read_excel("data.xlsx")   # ✅ rename your file to data.xlsx
    except:
        st.error("⚠️ File not found! Please upload the dataset.")
        uploaded_file = st.file_uploader("Upload Excel file", type=["xlsx"])
        if uploaded_file is not None:
            df = pd.read_excel(uploaded_file)
        else:
            st.stop()

    # Clean column names
    df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

    return df

df = load_data()

st.title("☕ Coffee Sales Dashboard")

# -------------------- FIX REVENUE --------------------
if 'revenue' not in df.columns:
    if 'transaction_qty' in df.columns and 'unit_price' in df.columns:
        df['revenue'] = df['transaction_qty'] * df['unit_price']
    elif 'quantity' in df.columns and 'unit_price' in df.columns:
        df['revenue'] = df['quantity'] * df['unit_price']

# -------------------- SIDEBAR --------------------
st.sidebar.header("Filters")

category = st.sidebar.multiselect(
    "Select Category",
    options=df.get('product_category', []).dropna().unique(),
    default=df.get('product_category', []).dropna().unique()
)

product_type = st.sidebar.multiselect(
    "Select Product Type",
    options=df.get('product_type', []).dropna().unique(),
    default=df.get('product_type', []).dropna().unique()
)

store = st.sidebar.multiselect(
    "Select Store Location",
    options=df.get('store_location', []).dropna().unique(),
    default=df.get('store_location', []).dropna().unique()
)

top_n = st.sidebar.slider("Top N Products", 5, 20, 10)

# -------------------- FILTER DATA --------------------
filtered_df = df.copy()

if 'product_category' in df.columns:
    filtered_df = filtered_df[filtered_df['product_category'].isin(category)]

if 'product_type' in df.columns:
    filtered_df = filtered_df[filtered_df['product_type'].isin(product_type)]

if 'store_location' in df.columns:
    filtered_df = filtered_df[filtered_df['store_location'].isin(store)]

# -------------------- KPIs --------------------
st.subheader("📊 Key Metrics")

col1, col2, col3 = st.columns(3)

col1.metric("Total Revenue", f"{filtered_df['revenue'].sum():,.2f}")

if 'transaction_qty' in filtered_df.columns:
    col2.metric("Total Quantity", int(filtered_df['transaction_qty'].sum()))
else:
    col2.metric("Total Quantity", "N/A")

if 'product_id' in filtered_df.columns:
    col3.metric("Total Products", filtered_df['product_id'].nunique())
else:
    col3.metric("Total Products", "N/A")

# -------------------- TOP PRODUCTS --------------------
st.subheader("🏆 Top Products by Revenue")

if 'product_id' in filtered_df.columns:
    top_products = (
        filtered_df.groupby('product_id')
        .agg({'revenue': 'sum'})
        .sort_values(by='revenue', ascending=False)
        .head(top_n)
        .reset_index()
    )

    fig1 = px.bar(top_products, x='product_id', y='revenue')
    st.plotly_chart(fig1, use_container_width=True)

# -------------------- CATEGORY DISTRIBUTION --------------------
st.subheader("📊 Category Revenue Distribution")

if 'product_category' in filtered_df.columns:
    cat_rev = filtered_df.groupby('product_category')['revenue'].sum().reset_index()

    fig2 = px.pie(cat_rev, names='product_category', values='revenue')
    st.plotly_chart(fig2, use_container_width=True)

# -------------------- SCATTER --------------------
st.subheader("📈 Popularity vs Revenue")

if 'product_category' in filtered_df.columns and 'transaction_qty' in filtered_df.columns:
    scatter_df = (
        filtered_df.groupby('product_category')
        .agg({'transaction_qty': 'sum', 'revenue': 'sum'})
        .reset_index()
    )

    fig3 = px.scatter(
        scatter_df,
        x='transaction_qty',
        y='revenue',
        size='revenue',
        hover_name='product_category'
    )

    st.plotly_chart(fig3, use_container_width=True)

# -------------------- DRILL DOWN --------------------
st.subheader("🔍 Product Drill-down")

if 'product_category' in filtered_df.columns:
    selected_product = st.selectbox(
        "Select Category",
        filtered_df['product_category'].unique()
    )

    drill_df = filtered_df[filtered_df['product_category'] == selected_product]

    st.dataframe(drill_df)