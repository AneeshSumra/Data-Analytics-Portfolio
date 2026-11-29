import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

#load the dataset
df= pd.read_csv ('Sample - Superstore.csv', encoding='latin-1')

#first look at the data
print("shape:", df.shape)
print("\nColumns:", df.columns.tolist())
print("\nFirst 5 rows:")
print(df.head())

#Q1 - Which category is most profitable?

category_profit = df.groupby('Category')['Profit'].sum().sort_values()

plt.figure(figsize=(8, 5))
bars = plt.barh(category_profit.index, category_profit.values, color=['#d9534f', '#f0ad4e', '#5cb85c'])
plt.title('Total Profit by Product Category', fontsize=14, fontweight='bold')
plt.xlabel('Total Profit (£)')
plt.tight_layout()
plt.savefig('chart1_category_profit.png', dpi=150)
plt.show()
print("\nCategory Profit Summary:")
print(category_profit)

# Q2- Which region performs best? 
region_data = df.groupby('Region')[['Sales', 'Profit']].sum().sort_values('Profit', ascending=False)

x = range(len(region_data))
width = 0.35

fig, ax = plt.subplots(figsize=(9, 5))
bars1 = ax.bar([i - width/2 for i in x], region_data['Sales'], width, label='Sales', color='#4e79a7')
bars2 = ax.bar([i + width/2 for i in x], region_data['Profit'], width, label='Profit', color='#59a14f')

ax.set_title('Sales vs Profit by Region', fontsize=14, fontweight='bold')
ax.set_xticks(list(x))
ax.set_xticklabels(region_data.index)
ax.set_ylabel('Amount ($)')
ax.legend()
plt.tight_layout()
plt.savefig('chart2_region_performance.png', dpi=150)
plt.show()
print("\nRegion Summary:")
print(region_data)

#Q 3: Does discounting hurt profit?
plt.figure(figsize=(8, 5))
plt.scatter(df['Discount'], df['Profit'], alpha=0.3, color='#e15759', edgecolors='none')
plt.axhline(y=0, color='black', linestyle='--', linewidth=0.8)
plt.title('Impact of Discount on Profit per Order', fontsize=14, fontweight='bold')
plt.xlabel('Discount Rate')
plt.ylabel('Profit ($)')
plt.tight_layout()
plt.savefig('chart3_discount_vs_profit.png', dpi=150)
plt.show()

# Average profit by discount level
print("\nAverage Profit by Discount Level:")
df['Discount_Band'] = pd.cut(df['Discount'], bins=[-0.1, 0, 0.2, 0.4, 0.6, 0.8, 1.0],
                              labels=['0%', '1-20%', '21-40%', '41-60%', '61-80%', '81-100%'])
print(df.groupby('Discount_Band', observed=True)['Profit'].mean().round(2))

# Question 4: Which customer segment drives revenue?
segment_data = df.groupby('Segment')[['Sales', 'Profit']].sum().sort_values('Sales', ascending=False)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 5))

ax1.pie(segment_data['Sales'], labels=segment_data.index, autopct='%1.1f%%',
        colors=['#4e79a7', '#f28e2b', '#59a14f'], startangle=90)
ax1.set_title('Sales by Customer Segment', fontweight='bold')

ax2.pie(segment_data['Profit'], labels=segment_data.index, autopct='%1.1f%%',
        colors=['#4e79a7', '#f28e2b', '#59a14f'], startangle=90)
ax2.set_title('Profit by Customer Segment', fontweight='bold')

plt.tight_layout()
plt.savefig('chart4_customer_segments.png', dpi=150)
plt.show()
print("\nSegment Summary:")
print(segment_data)