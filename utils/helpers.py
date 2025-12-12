"""
helpers module
Part of the Retail Sales Analytics Dashboard
"""
import pandas as pd
import streamlit as st
import plotly.express as px

def safe_multiselect(label, column, df, default_all=True):
    """
    Safe multiselect with existence check
    From original show_sales_analysis() function
    """
    if column in df.columns:
        options = sorted(df[column].dropna().unique())
        if default_all and options:
            return st.sidebar.multiselect(label, options, default=options)
        else:
            return st.sidebar.multiselect(label, options)
    else:
        st.sidebar.info(f"No '{column}' column found for filtering")
        return None

def show_geographic_map(df):
    """
    Geographic map visualization
    From original show_geographic_map() function
    """
    st.subheader("🌍 Geographic Analysis")

    # Auto-detect geographic column
    possible_geo_cols = ["State", "state", "Region", "region", "City", "city", "Location", "location"]
    geo_col = None
    
    for col in possible_geo_cols:
        if col in df.columns:
            geo_col = col
            break

    if geo_col is None:
        st.warning("⚠️ No geographic column found (e.g., State, City, Region). Map cannot be displayed.")
        return

    st.success(f"Using geographic column: **{geo_col}**")

    # Prepare data
    if 'Sales' in df.columns:
        region_sales = df.groupby(geo_col)['Sales'].sum().reset_index()
        
        try:
            fig = px.choropleth(
                region_sales,
                locations=geo_col,
                locationmode="USA-states",
                color="Sales",
                color_continuous_scale="Blues",
                title="Sales by Region"
            )
            st.plotly_chart(fig, use_container_width=True)
        except Exception as e:
            st.error(f"Map rendering failed: {e}")
            st.write("Showing data table instead:")
            st.dataframe(region_sales.sort_values('Sales', ascending=False), use_container_width=True)
    else:
        st.warning("No 'Sales' column for geographic analysis")

def apply_filters(df, filters_dict):
    """
    Apply multiple filters to dataframe
    """
    filtered_df = df.copy()
    
    for column, values in filters_dict.items():
        if values and column in filtered_df.columns:
            filtered_df = filtered_df[filtered_df[column].isin(values)]
    
    return filtered_df

def create_metric_card(value, label, delta=None, delta_color="normal"):
    """
    Create a styled metric card
    """
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.metric(label=label, value=value, delta=delta, delta_color=delta_color)
    
    return f"{label}: {value}"
