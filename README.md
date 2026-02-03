# 📊 Retail Sales Analytics Dashboard

An interactive sales intelligence platform built with Streamlit for real-time analytics, forecasting, and customer segmentation.

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- `pip` (Python package installer)

### Installation & Setup

1.  **Clone the repository**:
    ```bash
    git clone https://github.com/vkiller28/retail-sales-analytics-dashboard.git
    cd retail-sales-analytics-dashboard
    ```

2.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```
    *(The `requirements.txt` file lists all necessary Python libraries like `streamlit`, `pandas`, `plotly`, and `scikit-learn` for reproducibility.)[citation:3][citation:7]*

3.  **Run the dashboard**:
    ```bash
    streamlit run app.py
    ```
4.  Open your browser and navigate to the local URL displayed in the terminal (usually `http://localhost:8501`).

## 📖 How to Use the Dashboard

1.  **Overview**: View key performance indicators (KPIs), total sales, order trends, and high-level charts[citation:1].
2.  **Sales Analysis**: Use the sidebar filters to drill down into sales data by date, category, or region. Explore performance through interactive tabs[citation:5].
3.  **Customer Segmentation**: Analyze customer value using RFM scores and explore segments in a 3D plot.
4.  **Forecasting**: Generate and compare sales predictions using different forecasting models.
5.  **Insights**: Review automated business insights, performance summaries, and export filtered data.

## ✨ Features

- **📊 Interactive Sales Analysis**: Filter sales data by date, category, region with real-time charts
- **👥 Customer Segmentation**: RFM (Recency, Frequency, Monetary) analysis with 3D visualizations
- **🔮 Sales Forecasting**: Multiple models including Simple Moving Average and Linear Trend
- **📈 Business Insights**: Automated recommendations and performance metrics
- **🏗️ Modular Architecture**: Clean separation of UI, business logic, and data layers
- **🎨 Responsive Design**: Works on desktop and tablet screens


## 🔧 Customization for Your Data

To connect your own data:
1.  Place your CSV files in the `sample_data/` folder (or update paths in `core/data/loader.py`).
2.  Ensure your data has standard columns like `Order_Date`, `Sales`, `Customer_ID`, `Category`, and `Region`.
3.  The data loader will automatically adapt to available columns. For major schema changes, update the column mappings in `core/data/loader.py`.

## 🛠️ Technical Stack

| Component | Technology |
| :--- | :--- |
| **Framework** | Streamlit |
| **Data Processing** | Pandas, NumPy |
| **Visualizations** | Plotly, Matplotlib |
| **Forecasting** | Scikit-learn |
| **Styling** | Custom CSS |

## 📸 Dashboard Preview

| Page | Preview |
| :--- | :--- |
| **Overview** | ![Overview Dashboard](screenshots/overview.png) |
| **Sales Analysis** | ![Sales Analysis Dashboard](screenshots/sales_analysis.png) |
| **Forecasting** | ![Forecasting Dashboard](screenshots/forecasting.png) |

## 💼 Business Value

- Enables data-driven sales decisions  
- Identifies high-value customer segments  
- Helps forecast future revenue trends  
- Supports strategic planning


## 📝 License

This project is licensed under the **MIT License**. See the [LICENSE](LICENSE) file for details.

## 👨‍💻 Author

**Mukul Mhatre**
- GitHub: [@vkiller28](https://github.com/vkiller28)

---
*Built with a focus on clean architecture, usability, and maintainability.*
