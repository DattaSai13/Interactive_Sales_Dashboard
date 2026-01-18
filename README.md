# Week 6: Interactive Sales Dashboard
## Data Visualization Mastery with Seaborn & Plotly

---

## 📌 Project Overview
The Interactive Sales Dashboard project demonstrates advanced data visualization
techniques using Python. The project focuses on transforming sales data into
clear, meaningful, and interactive visual dashboards using Seaborn, Matplotlib,
and Plotly.

This dashboard helps analyze sales trends, product performance, regional
distribution, and customer behavior through both static and interactive charts.

---

## 🎯 Project Goals and Objectives
- Create statistical visualizations using Seaborn
- Design professional plots with customized styles
- Build multiple chart types for data analysis
- Create an interactive dashboard using Plotly
- Save visual outputs for reporting and presentation
- Present insights clearly using visual storytelling

---

## ⚙️ Setup Instructions

### Step 1: Install Python
- Download Python 3.x from https://www.python.org
- Select **Add Python to PATH** during installation
- Verify installation:
python --version


### Step 2: Install Required Libraries


pip install -r requirements.txt


### Step 3: Run the Project


python dashboard.py


Interactive charts will open in the browser and all visualizations will be saved
in the `visualizations/` folder.

---

## 🧱 Code Structure


Interactive_Sales_Dashboard/
│
├── dashboard.ipynb # Notebook version of dashboard
├── dashboard.py # Script version of dashboard
├── sales_data.csv # Dataset used for analysis
├── requirements.txt # Project dependencies
├── visualizations/ # Saved charts and dashboard outputs
│ ├── boxplot_price_by_product.png
│ ├── violin_sales_by_region.png
│ ├── correlation_heatmap.png
│ ├── dashboard_subplots.png
│ └── interactive_sales_dashboard.html
└── dashboard_demo.gif # Dashboard demonstration GIF


---

## 🖼️ Visual Documentation
The project generates the following visualizations:
- Box plot showing price distribution by product
- Violin plot showing sales distribution by region
- Correlation heatmap for numerical variables
- Multi-plot dashboard (2×2 layout)
- Interactive Plotly dashboard with hover effects

All visual outputs are stored in the `visualizations/` folder.

---

## 🔧 Technical Details

### Algorithm
1. Load sales dataset using Pandas
2. Clean and preprocess data
3. Create statistical plots using Seaborn
4. Generate correlation heatmaps
5. Design multi-plot dashboard layout
6. Build interactive charts using Plotly
7. Save all visual outputs for reporting

### Data Structures Used
- Pandas DataFrame
- Pandas Series

### Architecture
- Script-based and notebook-based workflow
- Seaborn and Matplotlib for static visualization
- Plotly for interactive visualization

---

## 🧪 Testing Evidence

### Test Case 1
- Input: sales_data.csv
- Expected Result: Data loads successfully
- Status: Passed

### Test Case 2
- Input: Visualization generation
- Expected Result: Charts saved in visualizations folder
- Status: Passed

### Test Case 3
- Input: Plotly interactive dashboard
- Expected Result: Browser-based interactive chart opens
- Status: Passed

---

## 🧠 Insights
- Certain products show higher sales variability
- Regional sales distribution differs significantly
- Quantity and total sales are positively correlated
- Interactive charts allow better exploration of sales patterns

---

## ✅ Project Status
Completed successfully and meets all Week 6 technical and quality standards.
