"""
Unit tests for the SKU Insights Agent.
"""

import unittest
import pandas as pd
import sys
import os

# Add src directory to path for imports
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from data_loader import DataLoader
from analytics import SKUAnalytics
from insights_generator import InsightsGenerator
from utils import validate_sku_format, safe_divide, get_monday_of_week


class TestDataLoader(unittest.TestCase):
    """Test cases for DataLoader class."""
    
    def setUp(self):
        self.loader = DataLoader()
    
    def test_validate_sku_format(self):
        """Test SKU format validation."""
        # Valid SKUs
        self.assertTrue(validate_sku_format("SKU_A001"))
        self.assertTrue(validate_sku_format("PRODUCT-123"))
        self.assertTrue(validate_sku_format("ABC123"))
        
        # Invalid SKUs
        self.assertFalse(validate_sku_format(""))
        self.assertFalse(validate_sku_format(None))
        self.assertFalse(validate_sku_format("SKU WITH SPACES"))
        self.assertFalse(validate_sku_format("SKU@123"))


class TestUtils(unittest.TestCase):
    """Test cases for utility functions."""
    
    def test_safe_divide(self):
        """Test safe division function."""
        self.assertEqual(safe_divide(10, 2), 5.0)
        self.assertEqual(safe_divide(10, 0), 0.0)
        self.assertEqual(safe_divide(10, 0, default=999), 999)
    
    def test_get_monday_of_week(self):
        """Test getting Monday of a week."""
        from datetime import datetime
        
        # Test with a Wednesday
        wednesday = datetime(2025, 11, 19)  # This is a Wednesday
        monday = get_monday_of_week(wednesday)
        self.assertEqual(monday.weekday(), 0)  # Monday is weekday 0
        self.assertEqual(monday.day, 17)  # Monday should be Nov 17


class TestAnalytics(unittest.TestCase):
    """Test cases for SKUAnalytics class."""
    
    def setUp(self):
        # Create sample data for testing
        sales_data = {
            'week_start': ['2025-11-04', '2025-11-04', '2025-11-11', '2025-11-11'],
            'sku': ['SKU_A001', 'SKU_B001', 'SKU_A001', 'SKU_B001'],
            'units_sold': [100, 50, 110, 45],
            'price': [19.99, 29.99, 19.99, 29.99]
        }
        
        inventory_data = {
            'sku': ['SKU_A001', 'SKU_B001'],
            'current_stock': [500, 200],
            'lead_time_days': [14, 21]
        }
        
        self.sales_df = pd.DataFrame(sales_data)
        self.inventory_df = pd.DataFrame(inventory_data)
        self.analytics = SKUAnalytics(self.sales_df, self.inventory_df)
    
    def test_get_top_performers(self):
        """Test top performers identification."""
        top_performers = self.analytics.get_top_performers(n=2, weeks=2)
        self.assertGreater(len(top_performers), 0)
        self.assertEqual(top_performers.iloc[0]['sku'], 'SKU_A001')  # Should be top performer


class TestInsightsGenerator(unittest.TestCase):
    """Test cases for InsightsGenerator class."""
    
    def setUp(self):
        self.generator = InsightsGenerator()
    
    def test_generate_full_report(self):
        """Test full report generation."""
        # Create empty DataFrames for testing
        empty_df = pd.DataFrame()
        
        report = self.generator.generate_full_report(
            top_performers=empty_df,
            slow_movers=empty_df,
            stockout_risks=empty_df,
            anomalies=empty_df
        )
        
        self.assertIn("SKU INSIGHTS SUMMARY", report)
        self.assertIn("TOP PERFORMERS", report)
        self.assertIn("SLOW MOVERS", report)


if __name__ == '__main__':
    unittest.main()
