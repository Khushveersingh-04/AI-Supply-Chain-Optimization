import streamlit as st
import pandas as pd
import requests
import plotly.express as px
import os

st.set_page_config(page_title="AI Supply Chain Optimization", layout="wide")

# Modern CSS injection
st.markdown("""
<style>
/* Modern Glassmorphism Theme */
.stApp {
    background-color: #0d1117;
    color: #e6edf3;
    font-family: 'Inter', sans-serif;
}
.metric-card {
    background: rgba(48, 54, 61, 0.4);
    border: 1px solid rgba(255, 255, 255, 0.1);
    box-shadow: 0 4px 30px rgba(0, 0, 0, 0.5);
    backdrop-filter: blur(5px);
    -webkit-backdrop-filter: blur(5px);
    border-radius: 12px;
    padding: 20px;
    margin-bottom: 20px;
    text-align: center;
}
.metric-value {
    font-size: 2.5rem;
    font-weight: bold;
    color: #58a6ff;
}
.metric-label {
    font-size: 1rem;
    color: #8b949e;
    text-transform: uppercase;
    letter-spacing: 1px;
}
h1 {
    color: #e6edf3 !important;
    text-align: center;
    margin-bottom: 2rem;
    background: -webkit-linear-gradient(120deg, #58a6ff 0%, #238636 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}
</style>
""", unsafe_allow_html=True)

st.title("AI-Powered Supply Chain Demand & Inventory Optimization")

# Load backend API URL - usually running locally on 8000
API_URL = os.getenv("API_URL", "http://localhost:8000")

@st.cache_data
def load_historical():
    path = "../data/synthetic_sales_data.csv"
    if os.path.exists(path):
        return pd.read_csv(path)
    return pd.DataFrame()

df = load_historical()

# Two column layout
col1, col2 = st.columns([2, 1])

with col1:
    st.markdown("### Historical vs Predicted Demand Trends")
    if not df.empty:
        # Simplification: Show actual historical sales for a selected product
        df['date'] = pd.to_datetime(df['date'])
        products = df['product_id'].unique().tolist()
        selected_product = st.selectbox("Select Product to Analyze:", products)
        
        prod_data = df[df['product_id'] == selected_product].copy()
        prod_data = prod_data.sort_values('date')
        
        # Plotly chart
        fig = px.line(prod_data, x="date", y="sales_quantity", 
                     title=f"Sales History for {selected_product}",
                     template="plotly_dark")
        fig.update_traces(line=dict(color="#58a6ff", width=2))
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.warning("Historical data not found. Please run the data generator first.")

with col2:
    st.markdown("### Inventory Recommendation Engine")
    
    st.markdown('<div class="metric-card">', unsafe_allow_html=True)
    
    with st.form("inventory_form"):
        pred_demand = st.number_input("Forecasted Average Daily Demand:", value=50, min_value=1)
        curr_stock = st.number_input("Current Stock physically in warehouse:", value=120, min_value=0)
        lead_time = st.number_input("Vendor Lead Time (days):", value=7, min_value=1)
        safety_stock = st.number_input("Safety Stock Threshold:", value=20, min_value=0)
        
        submit = st.form_submit_button("Optimize Inventory")
        
    if submit:
        try:
            res = requests.post(f"{API_URL}/inventory-suggestion", json={
                "current_stock": curr_stock,
                "predicted_demand": pred_demand,
                "lead_time_days": lead_time,
                "safety_stock": safety_stock
            })
            
            if res.status_code == 200:
                data = res.json()
                st.markdown(f'<div class="metric-value">{data["reorder_point"]}</div>', unsafe_allow_html=True)
                st.markdown(f'<div class="metric-label">Calculated Reorder Point</div>', unsafe_allow_html=True)
                
                # Dynamic Alert Box based on suggestion
                sugg = data["suggestion"]
                if "CRITICAL" in sugg:
                    st.error(sugg)
                elif "Restock soon" in sugg:
                    st.warning(sugg)
                elif "Reduce stock" in sugg:
                    st.info(sugg)
                else:
                    st.success(sugg)
            else:
                st.error("Failed to connect to Analytics Engine.")
        except Exception as e:
            st.error(f"Backend Offline. Ensure FastAPI is running on {API_URL}.")
    
    st.markdown('</div>', unsafe_allow_html=True)
