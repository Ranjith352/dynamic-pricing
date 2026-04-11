import pandas as pd
import os

def load_data():
    try:
        file_path = os.path.join(os.getcwd(), "Online Retail.csv")
        print("📂 Loading:", file_path)

        # 🔥 TRY MULTIPLE ENCODINGS
        try:
            df = pd.read_csv(file_path, encoding='latin1')
        except:
            df = pd.read_csv(file_path, encoding='ISO-8859-1')

        print("✅ Raw Columns:", df.columns.tolist())

        # 🔥 CLEAN COLUMN NAMES (IMPORTANT FIX)
        df.columns = df.columns.str.strip()

        # 🔥 VALIDATE REQUIRED COLUMNS
        required_cols = ['Description', 'Quantity', 'UnitPrice']
        for col in required_cols:
            if col not in df.columns:
                raise Exception(f"Missing column: {col}")

        # 🔥 CLEAN DATA
        df = df.dropna(subset=['Description', 'Quantity', 'UnitPrice'])
        df = df[df['Quantity'] > 0]
        df = df[df['UnitPrice'] > 0]

        print("✅ Cleaned Data Shape:", df.shape)

        return df

    except Exception as e:
        print("❌ Error loading dataset:", e)
        return pd.DataFrame()


def get_products(df):
    try:
        if df.empty:
            print("❌ Empty dataset")
            return pd.DataFrame()

        grouped = df.groupby('Description').agg({
            'Quantity': 'sum',
            'UnitPrice': 'mean'
        }).reset_index()

        print("✅ Products Loaded:", len(grouped))

        return grouped.head(50)

    except Exception as e:
        print("❌ Error processing products:", e)
        return pd.DataFrame()