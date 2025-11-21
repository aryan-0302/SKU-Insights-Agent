"""
Utility functions for the SKU Insights Agent.
"""

import os
from typing import List, Dict
import pandas as pd
from datetime import datetime, timedelta


def ensure_output_directory(output_path: str) -> None:
    """
    Ensure the output directory exists, create if necessary.
    
    Args:
        output_path: Path to the output file
    """
    output_dir = os.path.dirname(output_path)
    if output_dir and not os.path.exists(output_dir):
        os.makedirs(output_dir, exist_ok=True)


def format_number(num: float, as_currency: bool = False) -> str:
    """
    Format numbers for display with appropriate commas and currency symbols.
    
    Args:
        num: Number to format
        as_currency: Whether to format as currency
        
    Returns:
        Formatted number string
    """
    if as_currency:
        return f"${num:,.2f}"
    else:
        return f"{num:,.0f}" if num == int(num) else f"{num:,.2f}"


def calculate_weeks_between_dates(start_date: datetime, end_date: datetime) -> int:
    """
    Calculate the number of weeks between two dates.
    
    Args:
        start_date: Start date
        end_date: End date
        
    Returns:
        Number of weeks between dates
    """
    return ((end_date - start_date).days // 7) + 1


def validate_sku_format(sku: str) -> bool:
    """
    Basic validation for SKU format.
    
    Args:
        sku: SKU string to validate
        
    Returns:
        True if SKU format is acceptable
    """
    if not sku or not isinstance(sku, str):
        return False
    
    # Basic checks: not empty, reasonable length, no special characters that might cause issues
    if len(sku.strip()) == 0 or len(sku) > 50:
        return False
    
    # Allow alphanumeric, hyphens, underscores
    allowed_chars = set("ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789-_")
    return all(c.upper() in allowed_chars for c in sku)


def generate_date_range(start_date: datetime, weeks: int) -> List[datetime]:
    """
    Generate a list of weekly dates starting from a given date.
    
    Args:
        start_date: Starting date (should be a Monday)
        weeks: Number of weeks to generate
        
    Returns:
        List of datetime objects representing Monday dates
    """
    dates = []
    current_date = start_date
    
    for _ in range(weeks):
        dates.append(current_date)
        current_date += timedelta(weeks=1)
    
    return dates


def get_monday_of_week(date: datetime) -> datetime:
    """
    Get the Monday of the week for a given date.
    
    Args:
        date: Input date
        
    Returns:
        Monday of the same week
    """
    days_since_monday = date.weekday()
    monday = date - timedelta(days=days_since_monday)
    return monday.replace(hour=0, minute=0, second=0, microsecond=0)


def safe_divide(numerator: float, denominator: float, default: float = 0.0) -> float:
    """
    Safely divide two numbers, returning a default value if denominator is zero.
    
    Args:
        numerator: Numerator
        denominator: Denominator
        default: Default value to return if denominator is zero
        
    Returns:
        Result of division or default value
    """
    return numerator / denominator if denominator != 0 else default


def calculate_percentile(values: List[float], percentile: float) -> float:
    """
    Calculate a specific percentile of a list of values.
    
    Args:
        values: List of numeric values
        percentile: Percentile to calculate (0-100)
        
    Returns:
        Percentile value
    """
    if not values:
        return 0.0
    
    sorted_values = sorted(values)
    index = (percentile / 100) * (len(sorted_values) - 1)
    
    if index.is_integer():
        return sorted_values[int(index)]
    else:
        lower_index = int(index)
        upper_index = lower_index + 1
        weight = index - lower_index
        
        return sorted_values[lower_index] * (1 - weight) + sorted_values[upper_index] * weight


def create_sample_data_structure() -> Dict[str, List]:
    """
    Create sample data structure for testing purposes.
    
    Returns:
        Dictionary with sample sales and inventory data
    """
    # Generate sample SKUs
    skus = [f"SKU_{chr(65+i)}{str(j).zfill(3)}" for i in range(5) for j in range(1, 11)]
    
    # Generate sample sales data
    sales_data = []
    base_date = datetime(2025, 10, 21)  # A Monday
    
    for week in range(8):  # 8 weeks of data
        week_date = base_date + timedelta(weeks=week)
        
        for sku in skus[:20]:  # Use first 20 SKUs
            # Simulate varying sales patterns
            base_units = 50
            if "A" in sku:
                base_units = 100  # A series sells better
            elif "E" in sku:
                base_units = 10   # E series are slow movers
            
            # Add some randomness and trends
            units = max(0, base_units + (week * 5) + (hash(sku + str(week)) % 40 - 20))
            price = 19.99 + (hash(sku) % 50)
            
            sales_data.append({
                'week_start': week_date.strftime('%Y-%m-%d'),
                'sku': sku,
                'units_sold': units,
                'price': price,
                'channel': 'online' if hash(sku) % 2 else 'retail'
            })
    
    # Generate sample inventory data
    inventory_data = []
    for sku in skus[:25]:  # Include a few more SKUs in inventory
        stock = 500 + (hash(sku) % 1000)
        lead_time = 7 + (hash(sku) % 21)  # 7-28 days
        
        inventory_data.append({
            'sku': sku,
            'current_stock': stock,
            'lead_time_days': lead_time
        })
    
    return {
        'sales': sales_data,
        'inventory': inventory_data
    }


def export_sample_data_to_csv(output_dir: str = "sample_data") -> None:
    """
    Export sample data to CSV files for testing.
    
    Args:
        output_dir: Directory to save CSV files
    """
    ensure_output_directory(os.path.join(output_dir, "temp.txt"))
    
    sample_data = create_sample_data_structure()
    
    # Export sales data
    sales_df = pd.DataFrame(sample_data['sales'])
    sales_path = os.path.join(output_dir, "weekly_sales.csv")
    sales_df.to_csv(sales_path, index=False)
    
    # Export inventory data
    inventory_df = pd.DataFrame(sample_data['inventory'])
    inventory_path = os.path.join(output_dir, "weekly_inventory.csv")
    inventory_df.to_csv(inventory_path, index=False)
    
    print(f"Sample data exported to {output_dir}/")
    print(f"  - {len(sales_df)} sales records in weekly_sales.csv")
    print(f"  - {len(inventory_df)} inventory records in weekly_inventory.csv")
