import streamlit as st
import pandas as pd
import plotly.express as px

# -------------------- LOAD DATA --------------------
@st.cache_data
def load_data():
    df = pd.read_excel("C:/Users/shubham baraiya/Downloads/Afficionado Coffee Roasters (1).xlsx")
    
    # Clean column names
    df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")
    
    return df

df = load_data()

st.title("Coffee Sales Dashboard")

# -------------------- DEBUG (REMOVE LATER) --------------------
st.write("Columns:", df.columns)

# -------------------- FIX REVENUE --------------------
# Adjust based on your dataset
if 'revenue' not in df.columns:
    if 'transaction_qty' in df.columns and 'unit_price' in df.columns:
        df['revenue'] = df['transaction_qty'] * df['unit_price']
    elif 'quantity' in df.columns and 'unit_price' in df.columns:
        df['revenue'] = df['quantity'] * df['unit_price']

# -------------------- SIDEBAR --------------------
st.sidebar.header("Filters")

category = st.sidebar.multiselect(
    "Select Category",
    options=df['product_category'].dropna().unique(),
    default=df['product_category'].dropna().unique()
)

product_type = st.sidebar.multiselect(
    "Select Product Type",
    options=df['product_type'].dropna().unique(),
    default=df['product_type'].dropna().unique()
)

store = st.sidebar.multiselect(
    "Select Store Location",
    options=df['store_location'].dropna().unique(),
    default=df['store_location'].dropna().unique()
)

top_n = st.sidebar.slider("Top N Products", 5, 20, 10)

# -------------------- FILTER DATA --------------------
filtered_df = df[
    (df['product_category'].isin(category)) &
    (df['product_type'].isin(product_type)) &
    (df['store_location'].isin(store))
]

# -------------------- KPIs --------------------
st.subheader(" Key Metrics")

col1, col2, col3 = st.columns(3)

col1.metric("Total Revenue", f"{filtered_df['revenue'].sum():,.2f}")
col2.metric("Total Quantity", int(filtered_df['transaction_qty'].sum()))
col3.metric("Total Products", filtered_df['product_id'].nunique())

# -------------------- TOP PRODUCTS --------------------
st.subheader("Top Products by Revenue")

top_products = (
    filtered_df.groupby('product_id')
    .agg({'revenue': 'sum', 'transaction_qty': 'sum'})
    .sort_values(by='revenue', ascending=False)
    .head(top_n)
    .reset_index()
)

fig1 = px.bar(top_products, x='product_id', y='revenue')
st.plotly_chart(fig1, use_container_width=True)

# -------------------- CATEGORY DISTRIBUTION --------------------
st.subheader(" Category Revenue Distribution")

cat_rev = filtered_df.groupby('product_category')['revenue'].sum().reset_index()

fig2 = px.pie(cat_rev, names='product_category', values='revenue')
st.plotly_chart(fig2, use_container_width=True)

# -------------------- SCATTER --------------------
st.subheader("📈 Popularity vs Revenue")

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
st.subheader("Product Drill-down")

selected_product = st.selectbox(
    "Select Product",
    filtered_df['product_category'].unique()
)

drill_df = filtered_df[filtered_df['product_category'] == selected_product]

st.dataframe(drill_df)