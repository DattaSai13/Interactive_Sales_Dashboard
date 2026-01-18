import os

# Create visualizations folder if it doesn't exist
os.makedirs("visualizations", exist_ok=True)
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import plotly.express as px

# Load dataset
df = pd.read_csv("sales_data.csv")

# Print columns (debug check – you already saw this)
print(df.columns)

# ✅ Convert Date column (CORRECT)
df["Date"] = pd.to_datetime(df["Date"])

# Set seaborn theme
sns.set_theme(style="whitegrid", palette="viridis")

# -----------------------------
# 1️⃣ Box Plot – Price by Product
# -----------------------------
plt.figure(figsize=(8,5))
sns.boxplot(x="Product", y="Price", data=df)
plt.title("Price Distribution by Product")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# -----------------------------
# 2️⃣ Violin Plot – Sales by Region
# -----------------------------
plt.figure(figsize=(8,5))
sns.violinplot(x="Region", y="Total_Sales", data=df)
plt.title("Sales Distribution by Region")
plt.tight_layout()
plt.show()

# -----------------------------
# 3️⃣ Correlation Heatmap
# -----------------------------
numeric_df = df[["Quantity", "Price", "Total_Sales"]]

plt.figure(figsize=(8,6))
sns.heatmap(numeric_df.corr(), annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.tight_layout()
plt.show()

# -----------------------------
# 4️⃣ Interactive Plot – Plotly
# -----------------------------
fig = px.bar(
    df,
    x="Product",
    y="Total_Sales",
    color="Region",
    title="Interactive Sales by Product and Region",
    hover_data=["Quantity", "Price", "Customer_ID"]
)

fig.show()
