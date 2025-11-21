"""
Core analytics functions for SKU performance analysis.
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from typing import Dict, List, Tuple, Optional


class SKUAnalytics:
    """Core analytics engine for SKU performance analysis."""
    
    def __init__(self, sales_df: pd.DataFrame, inventory_df: pd.DataFrame):
        """
        Initialize with sales and inventory data.
        
        Args:
            sales_df: DataFrame with sales data
            inventory_df: DataFrame with inventory data
        """
        self.sales_df = sales_df.copy()
        self.inventory_df = inventory_df.copy()
        
        # Ensure proper date handling
        self.sales_df['week_start'] = pd.to_datetime(self.sales_df['week_start'])
        
        # Calculate derived metrics
        self._prepare_data()
    
    def _prepare_data(self):
        """Prepare data with calculated fields."""
        # Add revenue column
        self.sales_df['revenue'] = self.sales_df['units_sold'] * self.sales_df['price']
        
        # Get the latest week for reference
        self.latest_week = self.sales_df['week_start'].max()
        
        # Set inventory SKU as index for faster lookups
        self.inventory_lookup = self.inventory_df.set_index('sku').to_dict('index')
    
    def get_top_performers(self, n: int = 5, weeks: int = 4) -> pd.DataFrame:
        """
        Identify top performing SKUs by units sold in recent weeks.
        
        Args:
            n: Number of top performers to return
            weeks: Number of recent weeks to analyze
            
        Returns:
            DataFrame with top performers
        """
        cutoff_date = self.latest_week - timedelta(weeks=weeks-1)
        recent_sales = self.sales_df[self.sales_df['week_start'] >= cutoff_date]
        
        top_performers = (recent_sales.groupby('sku')
                         .agg({
                             'units_sold': 'sum',
                             'revenue': 'sum',
                             'week_start': 'count'
                         })
                         .rename(columns={'week_start': 'weeks_active'})
                         .sort_values('units_sold', ascending=False)
                         .head(n))
        
        # Add average per week
        top_performers['avg_units_per_week'] = (
            top_performers['units_sold'] / top_performers['weeks_active']
        )
        
        return top_performers.reset_index()
    
    def get_slow_movers(self, threshold_units_per_week: float = 10, weeks: int = 4) -> pd.DataFrame:
        """
        Identify slow-moving SKUs based on sales velocity.
        
        Args:
            threshold_units_per_week: Threshold below which SKUs are considered slow movers
            weeks: Number of recent weeks to analyze
            
        Returns:
            DataFrame with slow movers
        """
        cutoff_date = self.latest_week - timedelta(weeks=weeks-1)
        recent_sales = self.sales_df[self.sales_df['week_start'] >= cutoff_date]
        
        sku_performance = (recent_sales.groupby('sku')
                          .agg({
                              'units_sold': 'sum',
                              'week_start': 'count'
                          })
                          .rename(columns={'week_start': 'weeks_active'}))
        
        # Calculate average per week
        sku_performance['avg_units_per_week'] = (
            sku_performance['units_sold'] / sku_performance['weeks_active']
        )
        
        # Filter slow movers
        slow_movers = sku_performance[
            sku_performance['avg_units_per_week'] < threshold_units_per_week
        ].sort_values('avg_units_per_week')
        
        return slow_movers.reset_index()
    
    def get_stockout_risks(self, safety_factor: float = 1.5) -> pd.DataFrame:
        """
        Identify SKUs at risk of stockout based on current stock and sales velocity.
        
        Args:
            safety_factor: Multiplier for lead time to create safety buffer
            
        Returns:
            DataFrame with stockout risk analysis
        """
        # Calculate recent sales velocity (units per day)
        cutoff_date = self.latest_week - timedelta(weeks=4-1)  # Last 4 weeks
        recent_sales = self.sales_df[self.sales_df['week_start'] >= cutoff_date]
        
        sku_velocity = (recent_sales.groupby('sku')['units_sold'].sum() / (4 * 7))  # per day
        
        stockout_analysis = []
        
        for _, inv_row in self.inventory_df.iterrows():
            sku = inv_row['sku']
            current_stock = inv_row['current_stock']
            lead_time = inv_row['lead_time_days']
            
            if sku in sku_velocity.index:
                velocity = sku_velocity[sku]
                
                if velocity > 0:  # Only analyze SKUs with sales
                    days_of_stock = current_stock / velocity
                    required_stock_days = lead_time * safety_factor
                    
                    stockout_analysis.append({
                        'sku': sku,
                        'current_stock': current_stock,
                        'lead_time_days': lead_time,
                        'daily_velocity': velocity,
                        'days_of_stock_remaining': days_of_stock,
                        'required_stock_days': required_stock_days,
                        'at_risk': days_of_stock < required_stock_days
                    })
        
        df = pd.DataFrame(stockout_analysis)
        if len(df) > 0:
            # Sort by risk level (lowest days of stock first)
            df = df.sort_values('days_of_stock_remaining')
            return df[df['at_risk']].reset_index(drop=True)
        else:
            return pd.DataFrame()
    
    def detect_anomalies(self, threshold_std: float = 2.0) -> pd.DataFrame:
        """
        Detect anomalous sales patterns (spikes and dips).
        
        Args:
            threshold_std: Standard deviations from mean to consider anomalous
            
        Returns:
            DataFrame with detected anomalies
        """
        anomalies = []
        
        # Group by SKU and analyze week-over-week patterns
        for sku in self.sales_df['sku'].unique():
            sku_data = (self.sales_df[self.sales_df['sku'] == sku]
                       .sort_values('week_start'))
            
            if len(sku_data) >= 4:  # Need at least 4 weeks for meaningful analysis
                units = sku_data['units_sold'].values
                mean_units = np.mean(units)
                std_units = np.std(units)
                
                if std_units > 0:  # Avoid division by zero
                    for i, (_, row) in enumerate(sku_data.iterrows()):
                        z_score = (row['units_sold'] - mean_units) / std_units
                        
                        if abs(z_score) > threshold_std:
                            anomaly_type = 'spike' if z_score > 0 else 'dip'
                            
                            # Calculate percentage change from mean
                            pct_change = ((row['units_sold'] - mean_units) / mean_units) * 100
                            
                            anomalies.append({
                                'sku': sku,
                                'week_start': row['week_start'],
                                'units_sold': row['units_sold'],
                                'mean_units': mean_units,
                                'anomaly_type': anomaly_type,
                                'z_score': z_score,
                                'pct_change': pct_change
                            })
        
        df = pd.DataFrame(anomalies)
        if len(df) > 0:
            # Sort by absolute z-score (most anomalous first)
            df = df.reindex(df['z_score'].abs().sort_values(ascending=False).index)
            return df.reset_index(drop=True)
        else:
            return pd.DataFrame()
    
    def get_summary_stats(self) -> Dict:
        """
        Get overall summary statistics for the dataset.
        
        Returns:
            Dictionary with summary statistics
        """
        total_skus = self.sales_df['sku'].nunique()
        total_weeks = self.sales_df['week_start'].nunique()
        total_units = self.sales_df['units_sold'].sum()
        total_revenue = self.sales_df['revenue'].sum()
        
        # Date range
        min_week = self.sales_df['week_start'].min()
        max_week = self.sales_df['week_start'].max()
        
        return {
            'total_skus': total_skus,
            'total_weeks': total_weeks,
            'total_units_sold': total_units,
            'total_revenue': total_revenue,
            'date_range_start': min_week,
            'date_range_end': max_week,
            'avg_units_per_sku_per_week': total_units / (total_skus * total_weeks)
        }
