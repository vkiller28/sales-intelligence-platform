"""
insights module
Part of the Retail Sales Analytics Dashboard
"""
import streamlit as st
import pandas as pd
import plotly.express as px

def show_insights(df):
    """Show data insights and recommendations"""
    st.header("📋 Business Insights & Recommendations")
    
    # Key insights
    st.subheader("🔍 Key Business Insights")
    
    insights = []
    
    # Calculate insights
    if 'Sales' in df.columns:
        total_sales = df['Sales'].sum()
        insights.append(f"💰 **Total sales**: ${total_sales:,.2f}")
    
    if 'Customer_ID' in df.columns:
        total_customers = df['Customer_ID'].nunique()
        insights.append(f"👥 **Total customers**: {total_customers:,}")
    
    if 'Sales' in df.columns:
        avg_order_value = df['Sales'].mean()
        insights.append(f"📊 **Average order value**: ${avg_order_value:.2f}")
    
    # Top performers
    if 'Category' in df.columns and 'Sales' in df.columns:
        top_category = df.groupby('Category')['Sales'].sum().idxmax()
        insights.append(f"🏆 **Best performing category**: {top_category}")
    
    if 'Region' in df.columns and 'Sales' in df.columns:
        top_region = df.groupby('Region')['Sales'].sum().idxmax()
        insights.append(f"🌍 **Top region**: {top_region}")
    
    if 'Segment' in df.columns and 'Sales' in df.columns:
        top_segment = df.groupby('Segment')['Sales'].sum().idxmax()
        insights.append(f"👑 **Most valuable segment**: {top_segment}")
    
    # Display insights
    for insight in insights:
        st.markdown(f"- {insight}")
    
    # Recommendations
    st.subheader("💡 Strategic Recommendations")
    
    recommendations = [
        "🎯 **Focus on Champions**: Reward top customers with exclusive offers and loyalty programs",
        "📈 **Grow Potential Loyalists**: Implement targeted marketing campaigns to convert them to loyal customers",
        "⚠️ **Retain At-Risk Customers**: Reach out with personalized offers and customer service",
        "🔄 **Cross-sell Opportunities**: Promote complementary products to existing customers",
        "📊 **Inventory Optimization**: Use forecasting to optimize stock levels and reduce waste",
        "🌍 **Regional Expansion**: Consider expanding successful strategies from top regions to underperforming areas"
    ]
    
    for rec in recommendations:
        st.markdown(f"- {rec}")
    
    # Performance metrics
    st.subheader("📊 Performance Metrics")
    
    # Monthly performance if date column exists
    if 'Order_Date' in df.columns:
        df['Order_Date'] = pd.to_datetime(df['Order_Date'])
        df['YearMonth'] = df['Order_Date'].dt.to_period('M')
        
        monthly_performance = df.groupby('YearMonth').agg({
            'Sales': 'sum',
            'Customer_ID': 'nunique',
        }).round(2)
        
        monthly_performance.columns = ['Total Sales', 'Unique Customers']
        monthly_performance.index = monthly_performance.index.astype(str)
        
        st.dataframe(monthly_performance, use_container_width=True)
        
        # Monthly trend chart
        if len(monthly_performance) > 1:
            fig = px.line(
                x=monthly_performance.index,
                y=monthly_performance['Total Sales'],
                title="Monthly Sales Trend",
                labels={'x': 'Month', 'y': 'Sales ($)'}
            )
            st.plotly_chart(fig, use_container_width=True)
    
    # Export options
    st.subheader("📤 Export Data")
    
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("📊 Export Sales Summary"):
            if 'Category' in df.columns and 'Sales' in df.columns:
                summary_data = df.groupby('Category').agg({
                    'Sales': ['sum', 'mean', 'count'],
                }).round(2)
                
                summary_data.columns = ['Total Sales', 'Avg Sale', 'Orders']
                csv = summary_data.to_csv()
                
                st.download_button(
                    label="Download Sales Summary CSV",
                    data=csv,
                    file_name="sales_summary.csv",
                    mime="text/csv"
                )
            else:
                st.warning("Category or Sales data not available for export")
    
    with col2:
        if st.button("👥 Export Customer Data"):
            if 'Customer_ID' in df.columns:
                customer_summary = df.groupby('Customer_ID').agg({
                    'Sales': 'sum',
                }).round(2)
                
                customer_summary.columns = ['Total Sales']
                customer_summary['Orders'] = df.groupby('Customer_ID').size()
                
                if 'Order_Date' in df.columns:
                    customer_summary['Last Order'] = df.groupby('Customer_ID')['Order_Date'].max()
                
                csv = customer_summary.to_csv()
                
                st.download_button(
                    label="Download Customer Data CSV",
                    data=csv,
                    file_name="customer_summary.csv",
                    mime="text/csv"
                )
            else:
                st.warning("Customer_ID data not available for export")
    
    # Data quality insights
    st.subheader("🔍 Data Quality Insights")
    
    quality_metrics = []
    
    # Check for missing values
    missing_values = df.isnull().sum().sum()
    if missing_values > 0:
        quality_metrics.append(f"⚠️ **Missing values**: {missing_values} total missing cells")
    
    # Check for duplicates
    duplicates = df.duplicated().sum()
    if duplicates > 0:
        quality_metrics.append(f"⚠️ **Duplicate rows**: {duplicates} duplicate records")
    
    # Data completeness
    completeness = (1 - missing_values / (len(df) * len(df.columns))) * 100
    quality_metrics.append(f"📊 **Data completeness**: {completeness:.1f}%")
    
    # Display quality metrics
    if quality_metrics:
        for metric in quality_metrics:
            st.markdown(f"- {metric}")
    else:
        st.info("✅ Data quality appears good - no major issues detected")
