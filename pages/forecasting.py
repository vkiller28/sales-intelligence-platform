"""
forecasting module
Part of the Retail Sales Analytics Dashboard
"""
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta

def show_forecasting(df):
    """Show sales forecasting"""
    st.header("🔮 Sales Forecasting")
    
    # Forecasting parameters
    st.sidebar.subheader("🎛️ Forecast Settings")
    forecast_days = st.sidebar.slider("Forecast Days", 7, 90, 30)
    model_type = st.sidebar.selectbox("Model", ["Simple Moving Average", "Linear Trend"])
    
    # Check if we have time series data
    if 'Order_Date' not in df.columns or 'Sales' not in df.columns:
        st.warning("Forecasting requires 'Order_Date' and 'Sales' columns")
        return
    
    # Prepare time series data
    try:
        df['Order_Date'] = pd.to_datetime(df['Order_Date'])
        daily_sales = df.groupby(df['Order_Date'].dt.date)['Sales'].sum().reset_index()
        daily_sales.columns = ['date', 'sales']
        daily_sales['date'] = pd.to_datetime(daily_sales['date'])
        daily_sales = daily_sales.sort_values('date')
    except Exception as e:
        st.error(f"Error preparing time series data: {e}")
        return
    
    # Historical analysis
    st.subheader("📊 Historical Sales Analysis")
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Avg Daily Sales", f"${daily_sales['sales'].mean():.2f}")
    with col2:
        st.metric("Max Daily Sales", f"${daily_sales['sales'].max():.2f}")
    with col3:
        st.metric("Min Daily Sales", f"${daily_sales['sales'].min():.2f}")
    with col4:
        st.metric("Std Deviation", f"${daily_sales['sales'].std():.2f}")
    
    # Historical trend chart
    if not daily_sales.empty:
        fig = px.line(
            daily_sales,
            x='date',
            y='sales',
            title="Historical Daily Sales",
            labels={'date': 'Date', 'sales': 'Sales ($)'}
        )
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.warning("No historical data available for chart")
    
    # Forecasting
    if model_type == "Simple Moving Average":
        if st.button("📊 Generate Simple Forecast"):
            with st.spinner("Calculating forecast..."):
                # Simple moving average forecast
                window = min(14, len(daily_sales))
                if window > 0:
                    last_values = daily_sales['sales'].tail(window).mean()
                else:
                    last_values = daily_sales['sales'].mean() if not daily_sales.empty else 0
                
                # Create forecast dates
                last_date = daily_sales['date'].max() if not daily_sales.empty else pd.Timestamp.now()
                forecast_dates = pd.date_range(
                    start=last_date + timedelta(days=1),
                    periods=forecast_days,
                    freq='D'
                )
                
                # Simple forecast
                forecast_values = [last_values] * forecast_days
                
                # Plot
                fig = go.Figure()
                
                # Historical
                if not daily_sales.empty:
                    fig.add_trace(go.Scatter(
                        x=daily_sales['date'],
                        y=daily_sales['sales'],
                        mode='lines',
                        name='Historical',
                        line=dict(color='blue')
                    ))
                
                # Forecast
                fig.add_trace(go.Scatter(
                    x=forecast_dates,
                    y=forecast_values,
                    mode='lines',
                    name='Simple Forecast',
                    line=dict(color='red', width=3, dash='dash')
                ))
                
                fig.update_layout(
                    title=f"Simple Moving Average Forecast - Next {forecast_days} Days",
                    xaxis_title="Date",
                    yaxis_title="Sales ($)"
                )
                
                st.plotly_chart(fig, use_container_width=True)
                
                # Summary
                avg_forecast = np.mean(forecast_values)
                total_forecast = np.sum(forecast_values)
                
                col1, col2 = st.columns(2)
                with col1:
                    st.metric("Avg Daily Forecast", f"${avg_forecast:.2f}")
                with col2:
                    st.metric("Total Forecast", f"${total_forecast:.2f}")
    
    else:  # Linear Trend
        if st.button("📈 Generate Trend Forecast"):
            with st.spinner("Calculating linear trend..."):
                # Check if we have enough data for linear regression
                if len(daily_sales) < 2:
                    st.error("Need at least 2 data points for linear trend forecast")
                    return
                
                try:
                    from sklearn.linear_model import LinearRegression
                    
                    # Prepare data for regression
                    daily_sales['day_num'] = (daily_sales['date'] - daily_sales['date'].min()).dt.days
                    
                    X = daily_sales[['day_num']].values.reshape(-1, 1)
                    y = daily_sales['sales'].values
                    
                    # Fit model
                    model = LinearRegression()
                    model.fit(X, y)
                    
                    # Create forecast
                    last_day = daily_sales['day_num'].max()
                    forecast_day_nums = np.arange(last_day + 1, last_day + forecast_days + 1).reshape(-1, 1)
                    forecast_values = model.predict(forecast_day_nums)
                    
                    # Create forecast dates
                    last_date = daily_sales['date'].max()
                    forecast_dates = pd.date_range(
                        start=last_date + timedelta(days=1),
                        periods=forecast_days,
                        freq='D'
                    )
                    
                    # Plot
                    fig = go.Figure()
                    
                    # Historical
                    fig.add_trace(go.Scatter(
                        x=daily_sales['date'],
                        y=daily_sales['sales'],
                        mode='lines',
                        name='Historical',
                        line=dict(color='blue')
                    ))
                    
                    # Forecast
                    fig.add_trace(go.Scatter(
                        x=forecast_dates,
                        y=forecast_values,
                        mode='lines',
                        name='Trend Forecast',
                        line=dict(color='green', width=3, dash='dash')
                    ))
                    
                    fig.update_layout(
                        title=f"Linear Trend Forecast - Next {forecast_days} Days",
                        xaxis_title="Date",
                        yaxis_title="Sales ($)"
                    )
                    
                    st.plotly_chart(fig, use_container_width=True)
                    
                    # Summary
                    avg_forecast = np.mean(forecast_values)
                    total_forecast = np.sum(forecast_values)
                    trend = model.coef_[0]
                    
                    col1, col2, col3 = st.columns(3)
                    with col1:
                        st.metric("Avg Daily Forecast", f"${avg_forecast:.2f}")
                    with col2:
                        st.metric("Total Forecast", f"${total_forecast:.2f}")
                    with col3:
                        st.metric("Daily Trend", f"${trend:.2f}")
                        
                except ImportError:
                    st.error("scikit-learn is not installed. Install with: pip install scikit-learn")
                except Exception as e:
                    st.error(f"Error in linear trend forecast: {e}")
    
    # Model comparison note
    st.info("""
    **Note on Forecasting Models:**
    - **Simple Moving Average**: Uses average of recent sales. Good for stable patterns.
    - **Linear Trend**: Extends current trend. Good for consistent growth/decline.
    - For advanced forecasting (Prophet, ARIMA), install: `pip install prophet statsmodels`
    """)
