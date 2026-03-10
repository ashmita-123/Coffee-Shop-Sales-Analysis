import pandas as pd
import matplotlib.pyplot as plt

try:
    df = pd.read_excel('Coffee Shop Sales.xlsx')
    top_products = df.groupby('product_type')['transaction_qty'].sum().sort_values(ascending=False).head(5)

    # Styling the plot
    plt.figure(figsize=(12, 7)) # Making it slightly larger
    
    # 1. Changing color to 'Teal' and adding edge color
    bars = plt.bar(top_products.index, top_products.values, color='teal', edgecolor='black', linewidth=1.2)

    # 2. Adding Data Labels (Numbers on top of each bar)
    for bar in bars:
        yval = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2, yval + 200, int(yval), ha='center', va='bottom', fontweight='bold')

    # 3. Customizing Titles & Labels
    plt.title('Performance Analysis: Top 5 Coffee Shop Products', fontsize=18, fontweight='bold', color='darkslategray')
    plt.xlabel('Product Name', fontsize=13, fontweight='bold')
    plt.ylabel('Quantity Sold', fontsize=13, fontweight='bold')
    
    # 4. Adding a background grid for better readability
    plt.grid(axis='y', linestyle='--', alpha=0.5)

    plt.tight_layout()
    plt.show()

except Exception as e:
    print(f"Error: {e}")