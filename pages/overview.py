"""
Overview page
"""
import streamlit as st
import pandas as pd

def show_overview(df):
    """Show overview dashboard"""
    st.header("📊 Sales Overview")
    
    # Key metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        if 'Sales' in df.columns:
            total_sales = df['Sales'].sum()
            st.metric("💰 Total Sales", f"${total_sales:,.2f}")
        else:
            st.metric("💰 Total Sales", "N/A")
            
    with col2:
        total_orders = len(df)
        st.metric("📦 Total Orders", f"{total_orders:,}")
        
    with col3:
        if 'Customer_ID' in df.columns:
            unique_customers = df['Customer_ID'].nunique()
            st.metric("👥 Customers", f"{unique_customers:,}")
        else:
            st.metric("👥 Customers", "N/A")
            
    with col4:
        if 'Sales' in df.columns:
            avg_order_value = df['Sales'].mean()
            st.metric("📊 Avg Order Value", f"${avg_order_value:.2f}")
        else:
            st.metric("📊 Avg Order Value", "N/A")
    
    # Show basic info
    with st.expander("📋 Data Summary"):
        st.write(f"**Total Records:** {len(df)}")
        st.write(f"**Columns:** {', '.join(df.columns.tolist())}")
        
        if 'Order_Date' in df.columns:
            st.write(f"**Date Range:** {df['Order_Date'].min().date()} to {df['Order_Date'].max().date()}")
        
        # Show sample data
        st.write("**Sample Data (first 5 rows):**")
        st.dataframe(df.head(), use_container_width=True)
    
    return True
