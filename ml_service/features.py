import pandas as pd
import numpy as np

def create_features(input_data: dict) -> pd.DataFrame:
    """
    Transform raw input dictionary (from API request) into a DataFrame with features
    matching the training pipeline.
    """
    # Convert single dictionary to DataFrame (1 row)
    df = pd.DataFrame([input_data])
    
    # --- A. Competitor Pricing Features ---
    # Assume input has 'competitor_prices' list or specific fields
    # For this implementation, we expect explicit fields in input_data for simplicity
    # or we compute them here if limits are passed.
    
    # Ensure required columns exist, fill with defaults if missing (safety)
    required_float_cols = [
        'amazon_price', 'walmart_price', 'current_price', 
        'rating', 'review_count', 'category_avg_price', 
        'price_7d_ago', 'min_competitor_price', 'max_competitor_price'
    ]
    for col in required_float_cols:
        if col not in df.columns:
            df[col] = 0.0

    # 1. Aggregations
    # If explicit min/max not provided, calculate from known sources
    competitor_cols = ['amazon_price', 'walmart_price']
    
    # Handle zeros as missing for pricing aggregation if needed, or assume accurate.
    # We'll use numpy to ignore NaNs/zeros if strictly pricing.
    # Here we assume clean inputs or 0 means not available.
    
    # Explicit logic:
    prices = df[competitor_cols].replace(0, np.nan)
    df['avg_competitor_price'] = prices.mean(axis=1).fillna(df['current_price'])
    
    # If min/max are passed directly (e.g. from scraping service), use them. 
    # Otherwise derive.
    if 'min_competitor_price' not in input_data or input_data['min_competitor_price'] == 0:
         df['min_competitor_price'] = prices.min(axis=1).fillna(df['current_price'])
         
    if 'max_competitor_price' not in input_data or input_data['max_competitor_price'] == 0:
         df['max_competitor_price'] = prices.max(axis=1).fillna(df['current_price'])

    df['competitor_spread'] = df['max_competitor_price'] - df['min_competitor_price']
    
    # Discount Depth: How much cheaper/expensive are we vs max competitor?
    # (Just an example feature)
    df['discount_depth'] = (df['max_competitor_price'] - df['current_price']) / (df['max_competitor_price'] + 1e-9)

    # --- B. Temporal / Trend Features ---
    # price_trend_7d
    df['price_trend_7d'] = (df['current_price'] - df['price_7d_ago']) / (df['price_7d_ago'] + 1e-9)
    
    # --- C. Demand Proxy Features ---
    df['demand_proxy'] = df['rating'] * df['review_count']
    
    # --- D. Product Strength Features ---
    # is_premium: if price is significantly above category average
    df['is_premium'] = (df['current_price'] > (df['category_avg_price'] * 1.2)).astype(int)
    
    return df

def get_feature_names():
    """Returns the list of features expected by the model in order."""
    return [
        'avg_competitor_price',
        'min_competitor_price',
        'max_competitor_price',
        'competitor_spread',
        'discount_depth',
        'price_trend_7d',
        'demand_proxy',
        'is_premium',
        'rating',
        'review_count'
        # Add others as developed in Colab
    ]
