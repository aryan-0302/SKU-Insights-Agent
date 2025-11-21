"""
Main entry point for the SKU Insights Agent.
Orchestrates data loading, analysis, and report generation.
"""

import argparse
import os
import sys
from datetime import datetime

# Add src directory to path for imports
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from data_loader import DataLoader
from analytics import SKUAnalytics
from insights_generator import InsightsGenerator
from utils import ensure_output_directory


def main():
    """Main function to run the SKU Insights Agent."""
    parser = argparse.ArgumentParser(description='SKU Insights Agent - Analyze weekly sales and inventory data')
    parser.add_argument('--file', '-f', required=True, help='Path to weekly sales CSV file')
    parser.add_argument('--inventory', '-i', required=True, help='Path to weekly inventory CSV file')
    parser.add_argument('--output', '-o', default='out/sku_insights_summary.txt', 
                       help='Output file path (default: out/sku_insights_summary.txt)')
    parser.add_argument('--weeks', '-w', type=int, default=4, 
                       help='Number of recent weeks to analyze (default: 4)')
    parser.add_argument('--top-n', '-t', type=int, default=5, 
                       help='Number of top/bottom performers to show (default: 5)')
    
    args = parser.parse_args()
    
    try:
        # Ensure output directory exists
        ensure_output_directory(args.output)
        
        print("🔍 SKU Insights Agent Starting...")
        print(f"📊 Loading sales data from: {args.file}")
        print(f"📦 Loading inventory data from: {args.inventory}")
        
        # Load and validate data
        loader = DataLoader()
        sales_df = loader.load_sales_data(args.file)
        inventory_df = loader.load_inventory_data(args.inventory)
        
        print(f"✅ Loaded {len(sales_df)} sales records and {len(inventory_df)} inventory records")
        
        # Perform analytics
        analytics = SKUAnalytics(sales_df, inventory_df)
        
        print("🔬 Analyzing sales patterns...")
        top_performers = analytics.get_top_performers(n=args.top_n, weeks=args.weeks)
        slow_movers = analytics.get_slow_movers(threshold_units_per_week=10, weeks=args.weeks)
        stockout_risks = analytics.get_stockout_risks()
        anomalies = analytics.detect_anomalies()
        
        # Generate insights report
        print("📝 Generating insights report...")
        generator = InsightsGenerator()
        report = generator.generate_full_report(
            top_performers=top_performers,
            slow_movers=slow_movers,
            stockout_risks=stockout_risks,
            anomalies=anomalies,
            analysis_weeks=args.weeks
        )
        
        # Output results
        print("\n" + "="*60)
        print(report)
        print("="*60)
        
        # Write to file
        with open(args.output, 'w') as f:
            f.write(report)
        
        print(f"\n💾 Report saved to: {args.output}")
        print("🎉 Analysis complete!")
        
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    main()
