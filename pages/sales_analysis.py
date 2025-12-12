"""
sales_analysis module
Part of the Retail Sales Analytics Dashboard
"""
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from utils.helpers import safe_multiselect, show_geographic_map

def show_sales_analysis(df):
    """Show detailed sales analysis"""
    st.header("📈 Sales Analysis")
    
    # Sidebar filters heading
    st.sidebar.subheader("🔍 Filters")
    
    # Date range slider
    if 'Order_Date' in df.columns:
        min_date = df['Order_Date'].min().date()
        max_date = df['Order_Date'].max().date()
        start_date, end_date = st.sidebar.slider(
            "Select Date Range",
            min_value=min_date,
            max_value=max_date,
            value=(min_date, max_date)
        )
    else:
        st.sidebar.info("No 'Order_Date' column found. Date filtering disabled.")
        start_date, end_date = None, None
    
    # Apply date filter
    filtered_df = df.copy()
    if start_date is not None and end_date is not None and 'Order_Date' in filtered_df.columns:
        filtered_df = filtered_df[
            (filtered_df['Order_Date'].dt.date >= start_date) &
            (filtered_df['Order_Date'].dt.date <= end_date)
        ]
    
    # Category filter
    selected_category = safe_multiselect("Category", 'Category', filtered_df)
    
    # Apply category filter
    if selected_category is not None:
        filtered_df = filtered_df[filtered_df['Category'].isin(selected_category)]
    
    # If no records, warn and return
    if filtered_df.empty:
        st.warning("No data matches the selected filters.")
        return
    
    # Analysis tabs
    tab1, tab2, tab3, tab4 = st.tabs(["📊 Performance", "📅 Time Analysis", "🌍 Geographic", "🔍 Deep Dive"])
    
    # ---------- Tab 1: Performance ----------
    with tab1:
        col1, col2 = st.columns(2)
        
        with col1:
            # Top 10 Products by Sales
            if 'Product_Name' in filtered_df.columns and 'Sales' in filtered_df.columns:
                st.subheader("🏆 Top 10 Products by Sales")
                top_products = filtered_df.groupby('Product_Name')['Sales'].sum().sort_values(ascending=False).head(10)
                if not top_products.empty:
                    fig = px.bar(
                        x=top_products.values,
                        y=top_products.index,
                        orientation='h',
                        title="Top Products",
                        labels={'x': 'Sales ($)', 'y': 'Product'}
                    )
                    st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            # Profit by Category
            if 'Category' in filtered_df.columns and 'Profit' in filtered_df.columns:
                st.subheader("📊 Profit by Category")
                profit_by_category = filtered_df.groupby('Category')['Profit'].sum().sort_values(ascending=False)
                if not profit_by_category.empty:
                    fig = px.bar(
                        x=profit_by_category.index,
                        y=profit_by_category.values,
                        title="Total Profit by Category",
                        labels={'x': 'Category', 'y': 'Profit ($)'}
                    )
                    st.plotly_chart(fig, use_container_width=True)
    
    # ---------- Tab 2: Time Analysis ----------
    with tab2:
        if 'Order_Date' in filtered_df.columns and 'Sales' in filtered_df.columns:
            st.subheader("📈 Time Series Analysis")
            # Monthly aggregation
            filtered_df['YearMonth'] = filtered_df['Order_Date'].dt.to_period('M').astype(str)
            monthly_sales = filtered_df.groupby('YearMonth')['Sales'].sum()
            
            if not monthly_sales.empty:
                fig = px.line(
                    x=monthly_sales.index,
                    y=monthly_sales.values,
                    title="Monthly Sales Trend",
                    labels={'x': 'Month', 'y': 'Sales ($)'}
                )
                st.plotly_chart(fig, use_container_width=True)
    
    # ---------- Tab 3: Geographic ----------
    with tab3:
        show_geographic_map(filtered_df)
        
        # Regional performance
        if 'Region' in filtered_df.columns:
            st.subheader("🌍 Sales by Region")
            region_stats = filtered_df.groupby('Region').agg({
                'Sales': ['sum', 'mean', 'count'],
            }).round(2)
            
            # Flatten column names
            region_stats.columns = ['Total Sales', 'Avg Sale', 'Orders']
            st.dataframe(region_stats, use_container_width=True)
    
    # ---------- Tab 4: Deep Dive ----------
    with tab4:
        st.subheader("🔍 Detailed Analysis")
        
        # Customer segment performance
        if 'Segment' in filtered_df.columns:
            segment_analysis = filtered_df.groupby('Segment').agg({
                'Sales': ['sum', 'mean', 'count'],
                'Customer_ID': 'nunique'
            }).round(2)
            
            segment_analysis.columns = ['Total Sales', 'Avg Sale', 'Orders', 'Customers']
            st.dataframe(segment_analysis, use_container_width=True)
        
        # Sales distribution
        if 'Sales' in filtered_df.columns:
            st.subheader("📊 Sales Distribution")
            fig = px.histogram(
                filtered_df,
                x='Sales',
                nbins=30,
                title="Sales Distribution"
            )
            st.plotly_chart(fig, use_container_width=True)
    
    # Show filtered data summary
    with st.expander("📋 Filtered Data Summary"):
        st.write(f"**Filtered Records:** {len(filtered_df)} (from {len(df)} total)")
        st.write(f"**Date Range:** {start_date} to {end_date}")
        if selected_category:
            st.write(f"**Categories:** {', '.join(selected_category)}")
        
        st.write("**Sample of Filtered Data:**")
        st.dataframe(filtered_df.head(), use_container_width=True)
