"""
Data loading and validation utilities for the SKU Insights Agent.
"""

import pandas as pd
from datetime import datetime
import os


class DataLoader:
    """Handles loading and validation of CSV data files."""
    
    def __init__(self):
        self.required_sales_columns = ['week_start', 'sku', 'units_sold', 'price']
        self.optional_sales_columns = ['channel']
        self.required_inventory_columns = ['sku', 'current_stock', 'lead_time_days']
    
    def load_sales_data(self, file_path: str) -> pd.DataFrame:
        """
        Load and validate weekly sales data from CSV.
        
        Args:
            file_path: Path to the sales CSV file
            
        Returns:
            Validated pandas DataFrame with sales data
        """
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"Sales data file not found: {file_path}")
        
        try:
            df = pd.read_csv(file_path)
        except Exception as e:
            raise ValueError(f"Error reading sales CSV file: {str(e)}")
        
        # Validate required columns
        missing_cols = [col for col in self.required_sales_columns if col not in df.columns]
        if missing_cols:
            raise ValueError(f"Missing required columns in sales data: {missing_cols}")
        
        # Convert and validate data types
        df['week_start'] = pd.to_datetime(df['week_start'])
        df['units_sold'] = pd.to_numeric(df['units_sold'], errors='coerce')
        df['price'] = pd.to_numeric(df['price'], errors='coerce')
        
        # Remove rows with invalid data
        initial_count = len(df)
        df = df.dropna(subset=['week_start', 'units_sold', 'price'])
        
        if len(df) < initial_count:
            print(f"⚠️  Removed {initial_count - len(df)} rows with invalid data")
        
        # Ensure units_sold is non-negative
        df = df[df['units_sold'] >= 0]
        
        # Sort by week_start and SKU
        df = df.sort_values(['week_start', 'sku']).reset_index(drop=True)
        
        return df
    
    def load_inventory_data(self, file_path: str) -> pd.DataFrame:
        """
        Load and validate inventory data from CSV.
        
        Args:
            file_path: Path to the inventory CSV file
            
        Returns:
            Validated pandas DataFrame with inventory data
        """
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"Inventory data file not found: {file_path}")
        
        try:
            df = pd.read_csv(file_path)
        except Exception as e:
            raise ValueError(f"Error reading inventory CSV file: {str(e)}")
        
        # Validate required columns
        missing_cols = [col for col in self.required_inventory_columns if col not in df.columns]
        if missing_cols:
            raise ValueError(f"Missing required columns in inventory data: {missing_cols}")
        
        # Convert and validate data types
        df['current_stock'] = pd.to_numeric(df['current_stock'], errors='coerce')
        df['lead_time_days'] = pd.to_numeric(df['lead_time_days'], errors='coerce')
        
        # Remove rows with invalid data
        initial_count = len(df)
        df = df.dropna(subset=['current_stock', 'lead_time_days'])
        
        if len(df) < initial_count:
            print(f"⚠️  Removed {initial_count - len(df)} inventory rows with invalid data")
        
        # Ensure non-negative values
        df = df[(df['current_stock'] >= 0) & (df['lead_time_days'] >= 0)]
        
        return df
    
    def validate_data_consistency(self, sales_df: pd.DataFrame, inventory_df: pd.DataFrame):
        """
        Validate consistency between sales and inventory data.
        
        Args:
            sales_df: Sales data DataFrame
            inventory_df: Inventory data DataFrame
        """
        sales_skus = set(sales_df['sku'].unique())
        inventory_skus = set(inventory_df['sku'].unique())
        
        # SKUs in sales but not in inventory
        sales_only = sales_skus - inventory_skus
        if sales_only:
            print(f"⚠️  {len(sales_only)} SKUs in sales data but not in inventory: {list(sales_only)[:5]}{'...' if len(sales_only) > 5 else ''}")
        
        # SKUs in inventory but not in sales
        inventory_only = inventory_skus - sales_skus
        if inventory_only:
            print(f"⚠️  {len(inventory_only)} SKUs in inventory data but not in sales: {list(inventory_only)[:5]}{'...' if len(inventory_only) > 5 else ''}")
        
        common_skus = sales_skus & inventory_skus
        print(f"✅ {len(common_skus)} SKUs found in both sales and inventory data")
