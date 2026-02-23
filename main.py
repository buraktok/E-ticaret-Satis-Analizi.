import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime, timedelta

# 1. Veri Oluşturma (Veri Seti Kaynağı Simülasyonu)
np.random.seed(42)
dates = pd.date_range(start='2025-01-01', end='2025-12-31', freq='D')
categories = ['Electronics', 'Fashion', 'Home & Living', 'Beauty']
data = []

for date in dates:
    for _ in range(np.random.randint(5, 15)):
        category = np.random.choice(categories)
        # Mevsimsel dalgalanma ekleyelim (Örn: Q4'te Fashion artışı)
        base_sales = np.random.uniform(50, 500)
        if date.month in [11, 12] and category == 'Fashion':
            base_sales *= 1.5
        data.append([date, category, base_sales])

df = pd.DataFrame(data, columns=['Order_Date', 'Product_Category', 'Sales_Amount'])

# --- 2.1 ETL Steps (Raporundaki Maddeler) ---

# Date-Object Conversion & Day-of-Week Extraction
df['Order_Date'] = pd.to_datetime(df['Order_Date'])
df['Month'] = df['Order_Date'].dt.month_name()
df['Day_of_Week'] = df['Order_Date'].dt.day_name()

# Outlier Filtering (Test verilerini temizleme simülasyonu)
df = df[df['Sales_Amount'] < df['Sales_Amount'].quantile(0.99)]

# --- 2.2 Visual Insights ---

plt.style.use('seaborn-v0_8')
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 12))

# [Chart 1]: Monthly Revenue Trend
monthly_sales = df.groupby(df['Order_Date'].dt.to_period('M'))['Sales_Amount'].sum()
monthly_sales.plot(kind='line', marker='o', color='#2c3e50', ax=ax1)
ax1.set_title('Monthly Revenue Trend & Seasonal Velocity', fontsize=14)
ax1.set_ylabel('Total Sales ($)')
ax1.grid(True)

# [Chart 2]: Category-Wise Performance (Heatmap)
pivot_table = df.pivot_table(index='Product_Category', columns=df['Order_Date'].dt.month, values='Sales_Amount', aggfunc='sum')
sns.heatmap(pivot_table, annot=True, fmt=".0f", cmap="YlGnBu", ax=ax2)
ax2.set_title('Category Performance Heatmap (Monthly Correlation)', fontsize=14)
ax2.set_xlabel('Month (1-12)')

plt.tight_layout()
plt.show()