import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os


filename = "df_Orders.json" 


df = pd.read_json(filename)

print(f"\n Načteno {len(df)} řádků z {filename}")


base_name = os.path.splitext(filename)[0]
output_folder = f"{base_name}_vystup"
hist_folder = os.path.join(output_folder, "histogramy")
os.makedirs(hist_folder, exist_ok=True)


for col in df.columns:
    if df[col].dtype == 'object':
        df[col] = pd.to_numeric(df[col], errors='ignore')

for col in df.columns:
    if df[col].dtype == 'object' and ("timestamp" in col.lower() or "date" in col.lower()):
        df[col] = pd.to_datetime(df[col], errors="coerce")


# --- Statistika ---
numeric_df = df.select_dtypes(include=["number", "float", "int"])
missing = df.isnull().sum()
unique = df.nunique()
stats = numeric_df.describe() if not numeric_df.empty else pd.DataFrame()

# --- Uložení do Excelu ---
excel_path = os.path.join(output_folder, "analyza_vystup.xlsx")
with pd.ExcelWriter(excel_path, engine="openpyxl") as writer:
    if not stats.empty:
        stats.to_excel(writer, sheet_name="Statistika")
    missing.to_frame(name="Počet chybějících").to_excel(writer, sheet_name="Chybějící hodnoty")
    unique.to_frame(name="Počet unikátních").to_excel(writer, sheet_name="Unikátní hodnoty")
print(f"  Excel uložen: {excel_path}")

# --- Korelace ---
if not numeric_df.empty:
    corr_matrix = numeric_df.corr()
    if not corr_matrix.empty:
        plt.figure(figsize=(10, 6))
        sns.heatmap(corr_matrix, annot=True, cmap="coolwarm", fmt=".2f")
        plt.title("Korelační matice")
        plt.tight_layout()
        heatmap_path = os.path.join(output_folder, "korelace_heatmapa.png")
        plt.savefig(heatmap_path)
        plt.close()
        print(f"📈 Korelace uložena jako {heatmap_path}")

# --- Histogramy ---
for col in numeric_df.columns:
    plt.figure(figsize=(8, 4))
    sns.histplot(df[col].dropna(), kde=True)
    plt.title(f"Histogram: {col}")
    plt.xlabel(col)
    plt.ylabel("Počet")
    plt.grid(True)

    filepath = os.path.join(hist_folder, f"{col}_histogram.png")
    plt.savefig(filepath)
    plt.close()
    print(f"📊 Histogram uložen: {filepath}")
