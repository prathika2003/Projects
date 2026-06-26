import pandas as pd
import json

def process_csv(file_path):
    try:
        # Try different encodings
        try:
            df = pd.read_csv(file_path)
        except UnicodeDecodeError:
            df = pd.read_csv(file_path, encoding='latin1')
            
        # Basic cleaning - drop empty rows
        df.dropna(how='all', inplace=True)
        
        # Detect columns (case insensitive)
        cols = {c.lower(): c for c in df.columns}
        
        revenue_col = next((cols[c] for c in cols if 'revenue' in c or 'sales' in c or 'amount' in c), None)
        date_col = next((cols[c] for c in cols if 'date' in c or 'time' in c), None)
        product_col = next((cols[c] for c in cols if any(x in c for x in ['product', 'item', 'plan', 'type', 'category', 'tier'])), None)
        region_col = next((cols[c] for c in cols if any(x in c for x in ['region', 'city', 'country', 'state', 'industry', 'segment', 'market'])), None)
        
        if not product_col or not region_col:
            cat_cols = [c for c in df.columns if df[c].dtype == 'object' and c not in [date_col, revenue_col]]
            cat_cols = sorted([c for c in cat_cols if 1 < df[c].nunique() < 50], key=lambda x: df[x].nunique())
            
            if not product_col and len(cat_cols) > 0:
                product_col = cat_cols[0]
            if not region_col and len(cat_cols) > 1:
                region_col = cat_cols[1]
            elif not region_col and len(cat_cols) > 0:
                region_col = cat_cols[0]
        
        if not revenue_col:
            # Fallback: find first numeric column that isn't ID-like
            numeric_cols = df.select_dtypes(include=['number']).columns
            if len(numeric_cols) > 0:
                revenue_col = numeric_cols[0]
            else:
                return None, "No numeric revenue/sales column found. Please ensure your CSV has a column for sales or revenue."

        # Clean revenue column (remove currency symbols if any)
        if df[revenue_col].dtype == object:
            df[revenue_col] = df[revenue_col].replace('[\$,]', '', regex=True).astype(float)

        # Calculations
        total_revenue = float(df[revenue_col].sum())
        total_orders = len(df)
        avg_order_value = total_revenue / total_orders if total_orders > 0 else 0
        
        top_product = "N/A"
        if product_col:
            top_product = str(df.groupby(product_col)[revenue_col].sum().idxmax())

        # Regional distribution (Top 5)
        regional_data = {}
        if region_col:
            regional_data = df.groupby(region_col)[revenue_col].sum().sort_values(ascending=False).head(5).to_dict()

        # Monthly Trends
        monthly_trends = {}
        if date_col:
            try:
                df[date_col] = pd.to_datetime(df[date_col], errors='coerce')
                df = df.dropna(subset=[date_col])
                df['month_year'] = df[date_col].dt.strftime('%Y-%m')
                monthly_trends = df.groupby('month_year')[revenue_col].sum().sort_index().to_dict()
            except:
                pass

        # Growth Rate
        growth_rate = 0.0
        if len(monthly_trends) > 1:
            months = sorted(monthly_trends.keys())
            last_month = monthly_trends[months[-1]]
            prev_month = monthly_trends[months[-2]]
            if prev_month > 0:
                growth_rate = ((last_month - prev_month) / prev_month) * 100

        # Product performance for bar chart (Top 10)
        product_performance = {}
        if product_col:
            product_performance = df.groupby(product_col)[revenue_col].sum().sort_values(ascending=False).head(10).to_dict()

        summary = {
            "total_revenue": round(total_revenue, 2),
            "total_orders": total_orders,
            "avg_order_value": round(avg_order_value, 2),
            "top_product": top_product,
            "growth_rate": round(growth_rate, 2),
            "regional_data": regional_data,
            "monthly_trends": monthly_trends,
            "product_performance": product_performance
        }
        
        return summary, None
    except Exception as e:
        return None, str(e)
