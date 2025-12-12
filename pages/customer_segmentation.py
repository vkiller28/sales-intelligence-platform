"""
customer_segmentation module
Part of the Retail Sales Analytics Dashboard
"""
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from core.data.loader import load_rfm_data

def show_customer_segmentation(df):
    """Show customer segmentation analysis"""
    st.header("👥 Customer Segmentation")
    
    # Load RFM data
    rfm_data = load_rfm_data()
    
    if rfm_data is None:
        st.info("RFM analysis data not found. Running basic customer analysis instead...")
        show_basic_customer_analysis(df)
        return
    
    # Segment overview
    st.subheader("📊 Customer Segment Overview")
    
    if 'Segment' in rfm_data.columns:
        segment_summary = rfm_data.groupby('Segment').agg({
            'Customer_ID': 'count',
            'Recency': 'mean',
            'Frequency': 'mean',
            'Monetary': ['mean', 'sum']
        }).round(2)
        
        # Flatten column names
        segment_summary.columns = ['Customers', 'Avg Recency', 'Avg Frequency', 'Avg Monetary', 'Total Revenue']
        segment_summary['Percentage'] = (segment_summary['Customers'] / segment_summary['Customers'].sum() * 100).round(2)
        
        st.dataframe(segment_summary, use_container_width=True)
    else:
        st.warning("No 'Segment' column in RFM data")
    
    # Visualizations
    col1, col2 = st.columns(2)
    
    with col1:
        # Segment distribution
        if 'Segment' in rfm_data.columns:
            segment_counts = rfm_data['Segment'].value_counts()
            if not segment_counts.empty:
                fig = px.pie(
                    values=segment_counts.values,
                    names=segment_counts.index,
                    title="Customer Segment Distribution"
                )
                st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Revenue by segment
        if 'Segment' in rfm_data.columns and 'Monetary' in rfm_data.columns:
            revenue_by_segment = rfm_data.groupby('Segment')['Monetary'].sum().sort_values(ascending=False)
            if not revenue_by_segment.empty:
                fig = px.bar(
                    x=revenue_by_segment.values,
                    y=revenue_by_segment.index,
                    orientation='h',
                    title="Total Revenue by Segment"
                )
                st.plotly_chart(fig, use_container_width=True)
    
    # 3D scatter plot if we have the data
    if all(col in rfm_data.columns for col in ['Frequency', 'Monetary', 'Recency', 'Segment']):
        st.subheader("🎯 RFM Analysis 3D View")
        fig = px.scatter_3d(
            rfm_data.sample(min(100, len(rfm_data))),  # Sample for performance
            x='Frequency',
            y='Monetary',
            z='Recency',
            color='Segment',
            title="3D RFM Customer Segments",
            size_max=10
        )
        st.plotly_chart(fig, use_container_width=True)
    
    # Segment details
    if 'Segment' in rfm_data.columns:
        st.subheader("📋 Segment Details")
        segments = rfm_data['Segment'].unique()
        selected_segment = st.selectbox("Select Segment", segments)
        
        if selected_segment:
            segment_data = rfm_data[rfm_data['Segment'] == selected_segment]
            
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Customers", len(segment_data))
            with col2:
                if 'Monetary' in segment_data.columns:
                    st.metric("Avg Monetary", f"${segment_data['Monetary'].mean():.2f}")
            with col3:
                if 'Monetary' in segment_data.columns:
                    st.metric("Total Revenue", f"${segment_data['Monetary'].sum():.2f}")
            
            # Show sample customers
            st.write(f"**Sample customers in {selected_segment} segment:**")
            display_cols = ['Customer_ID']
            for col in ['Recency', 'Frequency', 'Monetary', 'R_Score', 'F_Score', 'M_Score']:
                if col in segment_data.columns:
                    display_cols.append(col)
            
            st.dataframe(
                segment_data[display_cols].head(10),
                use_container_width=True
            )

def show_basic_customer_analysis(df):
    """Fallback customer analysis when RFM data is not available"""
    st.info("Showing basic customer analysis...")
    
    if 'Customer_ID' in df.columns:
        # Basic customer metrics
        unique_customers = df['Customer_ID'].nunique()
        total_orders = len(df)
        orders_per_customer = total_orders / unique_customers if unique_customers > 0 else 0
        
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Unique Customers", f"{unique_customers:,}")
        with col2:
            st.metric("Total Orders", f"{total_orders:,}")
        with col3:
            st.metric("Avg Orders per Customer", f"{orders_per_customer:.2f}")
        
        # Top customers by sales
        if 'Sales' in df.columns:
            st.subheader("🏆 Top Customers by Sales")
            top_customers = df.groupby('Customer_ID')['Sales'].sum().sort_values(ascending=False).head(10)
            
            if not top_customers.empty:
                fig = px.bar(
                    x=top_customers.values,
                    y=top_customers.index,
                    orientation='h',
                    title="Top 10 Customers by Total Sales",
                    labels={'x': 'Total Sales ($)', 'y': 'Customer ID'}
                )
                st.plotly_chart(fig, use_container_width=True)
        
        # Customer segment analysis (if Segment column exists)
        if 'Segment' in df.columns:
            st.subheader("👥 Customer Segments")
            segment_dist = df['Segment'].value_counts()
            
            col1, col2 = st.columns(2)
            with col1:
                fig = px.pie(
                    values=segment_dist.values,
                    names=segment_dist.index,
                    title="Customer Segment Distribution"
                )
                st.plotly_chart(fig, use_container_width=True)
            
            with col2:
                if 'Sales' in df.columns:
                    sales_by_segment = df.groupby('Segment')['Sales'].sum()
                    fig = px.bar(
                        x=sales_by_segment.values,
                        y=sales_by_segment.index,
                        orientation='h',
                        title="Sales by Customer Segment"
                    )
                    st.plotly_chart(fig, use_container_width=True)
    else:
        st.warning("No 'Customer_ID' column found for customer analysis")
