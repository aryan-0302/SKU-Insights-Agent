#!/usr/bin/env python3
"""
Quick demo script for the SKU Insights Agent.
Run this to see a quick demonstration of the agent's capabilities.
"""

import os
import sys
import subprocess

def run_demo():
    """Run a quick demo of the SKU Insights Agent."""
    print(" SKU Insights Agent - Quick Demo")
    print("=" * 50)
    
    # Check if we're in the right directory
    if not os.path.exists("src/run_agent.py"):
        print("Please run this script from the SKU Insights Agent root directory")
        return
    
    # Check if virtual environment is activated
    if not os.environ.get('VIRTUAL_ENV'):
        print("Virtual environment not detected. Attempting to activate...")
        print("If this fails, please run: source .venv/bin/activate")
    
    try:
        # Run the agent with sample data
        cmd = [
            sys.executable, 
            "src/run_agent.py", 
            "--file", "sample_data/weekly_sales.csv",
            "--inventory", "sample_data/weekly_inventory.csv"
        ]

        print("Running SKU Insights Agent with sample data...")
        print("Command:", " ".join(cmd))
        print()
        
        result = subprocess.run(cmd, capture_output=False, text=True)
        
        if result.returncode == 0:
            print("\n Demo completed successfully!")
            print("Check 'out/sku_insights_summary.txt' for the full report")
        else:
            print(f"\n Demo failed with return code: {result.returncode}")
    
    except FileNotFoundError:
        print("Python not found. Please ensure Python is installed and in your PATH.")
    except Exception as e:
        print(f"Error running demo: {str(e)}")

if __name__ == "__main__":
    run_demo()
