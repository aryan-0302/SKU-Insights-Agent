#!/bin/bash

# SKU Insights Agent Setup Script

echo "🚀 Setting up SKU Insights Agent..."

# Create virtual environment
echo "📦 Creating virtual environment..."
python3 -m venv .venv

# Activate virtual environment
echo "🔌 Activating virtual environment..."
source .venv/bin/activate

# Install dependencies
echo "📥 Installing dependencies..."
pip install -r requirements.txt

echo "✅ Setup complete!"
echo ""
echo "🎯 To get started:"
echo "   1. Activate the virtual environment: source .venv/bin/activate"
echo "   2. Run the agent: python src/run_agent.py --file sample_data/weekly_sales.csv --inventory sample_data/weekly_inventory.csv"
echo ""
echo "📊 Sample data is available in the sample_data/ directory"
echo "📝 Results will be saved to out/sku_insights_summary.txt"
