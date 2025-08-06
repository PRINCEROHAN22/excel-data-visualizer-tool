import pandas as pd
import matplotlib.pyplot as plt
import os

def visualize_excel_data(file_path):
    try:
        df = pd.read_excel(file_path, engine='openpyxl')

        # Create a folder to store charts
        chart_dir = "charts"
        os.makedirs(chart_dir, exist_ok=True)

        # Loop through numeric columns and generate charts
        numeric_cols = df.select_dtypes(include='number').columns

        for col in numeric_cols:
            plt.figure(figsize=(8, 4))
            df[col].plot(kind='bar', title=f"{col} Chart")
            plt.xlabel("Index")
            plt.ylabel(col)
            plt.tight_layout()
            chart_path = os.path.join(chart_dir, f"{col}_chart.png")
            plt.savefig(chart_path)
            plt.close()
            print(f"Saved: {chart_path}")

        print("\n✅ All charts saved in 'charts' folder.")

    except Exception as e:
        print(f"❌ Error: {e}")

# Example use
if __name__ == "__main__":
    excel_file = input("Enter path to Excel file: ")
    visualize_excel_data(excel_file)
