#!/usr/bin/env python3
"""
Enhanced Retail Sales Dashboard - Modular Version
"""
import streamlit as st

# Import our new modules
try:
    from core.data.loader import load_sales_data, load_rfm_data
    from utils.helpers import show_geographic_map, safe_multiselect, apply_filters, create_metric_card
    HAS_MODULES = True
except ImportError as e:
    st.error(f"Module import error: {e}")
    st.info("Some modules are not yet migrated. Using fallback mode.")
    HAS_MODULES = False

# Page config
st.set_page_config(
    page_title="Retail Sales Dashboard (Enhanced)",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Load custom CSS
def load_css():
    try:
        with open("assets/styles.css", "r") as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
    except:
        # Fallback CSS
        st.markdown("""
        <style>
            .main-header { 
                font-size: 3rem; 
                color: #1f77b4; 
                text-align: center; 
                margin-bottom: 2rem; 
            }
            .metric-card { 
                background-color: #f0f2f6; 
                padding: 1rem; 
                border-radius: 0.5rem; 
                margin: 0.5rem 0; 
            }
            .sidebar-header { 
                font-size: 1.5rem; 
                color: #ff7f0e; 
                margin-bottom: 1rem; 
            }
        </style>
        """, unsafe_allow_html=True)

def main():
    """Main application"""
    load_css()
    
    st.markdown('<h1 class="main-header">🛒 Retail Sales Analytics (Enhanced)</h1>', 
                unsafe_allow_html=True)
    
    st.sidebar.markdown("## 📋 Navigation")
    
    # Navigation options - Updated to match fallback
    page_options = ["📊 Overview", "📈 Sales Analysis", "👥 Customer Segmentation", 
                   "🔮 Sales Forecasting", "📋 Data Insights"]
    selected_page = st.sidebar.selectbox("Choose Analysis", page_options)
    
    # Data loading
    with st.spinner("Loading data..."):
        df = load_sales_data()
    
    if df is None or df.empty:
        st.error("Unable to load data. Please check data files.")
        return
    
    # Display selected page
    if selected_page == "📊 Overview":
        try:
            from pages.overview import show_overview
            show_overview(df)
        except ImportError as e:
            st.warning("Overview page not fully migrated yet")
            show_fallback_view(df, "Overview")
            
    elif selected_page == "📈 Sales Analysis":
        try:
            from pages.sales_analysis import show_sales_analysis
            show_sales_analysis(df)
        except ImportError as e:
            st.warning("Sales Analysis page not migrated yet")
            show_fallback_view(df, "Sales Analysis")
            
    elif selected_page == "👥 Customer Segmentation":
        try:
            from pages.customer_segmentation import show_customer_segmentation
            show_customer_segmentation(df)
        except ImportError as e:
            st.warning("Customer Segmentation page not migrated yet")
            show_fallback_view(df, "Customer Segmentation")
            
    elif selected_page == "🔮 Sales Forecasting":
        try:
            from pages.forecasting import show_forecasting
            show_forecasting(df)
        except ImportError as e:
            st.warning("Forecasting page not migrated yet")
            show_fallback_view(df, "Forecasting")
            
    elif selected_page == "📋 Data Insights":
        try:
            from pages.insights import show_insights
            show_insights(df)
        except ImportError as e:
            st.warning("Insights page not migrated yet")
            show_fallback_view(df, "Insights")

def show_fallback_view(df, page_name):
    """Fallback view when pages aren't migrated"""
    st.info(f"🚧 {page_name} page is under construction - Migrating from original code...")
    
    st.write(f"**Data loaded:** {len(df)} rows, {len(df.columns)} columns")
    
    if 'Order_Date' in df.columns:
        st.write(f"**Date range:** {df['Order_Date'].min().date()} to {df['Order_Date'].max().date()}")
    
    # Show data preview
    with st.expander("Data Preview"):
        st.dataframe(df.head(), use_container_width=True)
    
    # Show column info
    with st.expander("Column Information"):
        for col in df.columns:
            st.write(f"**{col}**: {df[col].dtype}, {df[col].notna().sum()} non-null values")

if __name__ == "__main__":
    main()
