# 🚀 SKU Insights Agent - Complete Project

## 📋 Project Overview

**SKU Insights Agent** is a complete, production-ready analytics tool that processes weekly SKU sales and inventory data to provide actionable business insights. Built following the specifications from your attached workflow images, it delivers comprehensive reporting on top performers, slow movers, stockout risks, and sales anomalies.

## 🏗️ Architecture & Features

### Core Capabilities
- **📊 Top Performer Analysis**: Identifies highest-selling SKUs by units and revenue
- **🐌 Slow Mover Detection**: Flags underperforming products requiring attention
- **⚠️ Stockout Risk Analysis**: Predicts inventory shortages based on velocity and lead times
- **📈 Anomaly Detection**: Statistical analysis to detect sales spikes and dips
- **📝 Smart Reporting**: Generates executive summaries with actionable recommendations

### Technical Excellence
- **🔧 Robust Data Validation**: CSV format checking and data quality assurance
- **⚡ Performance Optimized**: Efficient pandas-based analytics engine
- **🎯 Configurable Parameters**: Customizable thresholds and analysis periods
- **📊 Interactive Analysis**: Jupyter notebook for deep-dive exploration
- **🧪 Test Coverage**: Comprehensive unit test suite

## 📁 Complete Project Structure

```
SKU Insights Agent/
├── 📄 README.md                    # Complete documentation
├── ⚙️  requirements.txt             # Python dependencies
├── 🔧 config.ini                  # Configuration settings
├── 🚀 setup.sh                    # Environment setup script
├── 🎯 demo.py                     # Quick demo runner
├── 📊 interactive_analysis.ipynb  # Jupyter analysis notebook
├── 📜 CHANGELOG.md               # Version history
│
├── 📁 src/                        # Core application code
│   ├── 🐍 __init__.py
│   ├── 🎮 run_agent.py           # Main entry point
│   ├── 📥 data_loader.py         # CSV loading and validation
│   ├── 🔬 analytics.py           # Core analytics engine
│   ├── 📝 insights_generator.py   # Report generation
│   └── 🛠️ utils.py               # Utility functions
│
├── 📁 sample_data/               # Test data
│   ├── 📊 weekly_sales.csv       # Sample sales data (75 records)
│   └── 📦 weekly_inventory.csv   # Sample inventory data (25 records)
│
├── 📁 out/                       # Generated reports
│   └── 📋 sku_insights_summary.txt
│
├── 📁 tests/                     # Unit test suite
│   └── 🧪 test_sku_insights.py
│
└── 📁 .venv/                     # Virtual environment
    └── 📚 [Python packages...]
```

## 🎮 Quick Start Guide

### 1. 🔧 Setup Environment
```bash
# Clone or extract the project
cd "SKU Insights Agent"

# Run the setup script
./setup.sh

# Or manually:
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### 2. 🚀 Run Analysis
```bash
# Quick demo with sample data
python demo.py

# Or run directly
source .venv/bin/activate
python src/run_agent.py --file sample_data/weekly_sales.csv --inventory sample_data/weekly_inventory.csv
```

### 3. 📊 Interactive Analysis
```bash
# Launch Jupyter notebook for detailed exploration
jupyter notebook interactive_analysis.ipynb
```

## 📊 Sample Output

The agent generates comprehensive reports like this:

```
============================================================
SKU INSIGHTS SUMMARY - Generated on 2025-11-20 17:37:10
============================================================

🏆 TOP PERFORMERS (Last 4 weeks):
   • SKU_A003: 698 units sold (avg 174/week, $27,913 revenue)
   • SKU_A001: 670 units sold (avg 168/week, $13,393 revenue)
   • SKU_A002: 642 units sold (avg 160/week, $19,254 revenue)

⚠️  STOCKOUT RISKS:
   • SKU_C001: 10 days stock remaining (lead time: 7 days)
   • SKU_A001: 10 days stock remaining (lead time: 14 days)

💡 RECOMMENDATIONS:
   • 🚨 URGENT: Reorder stock for SKUs with <14 days remaining
   • Ensure adequate stock levels for top performers
   • Consider expanding marketing for high-performing SKUs
============================================================
```

## 📈 Data Formats Supported

### Sales Data (weekly_sales.csv)
- `week_start`: YYYY-MM-DD (Monday of week)
- `sku`: Product identifier
- `units_sold`: Integer units sold
- `price`: Unit price (float)
- `channel`: Sales channel (optional)

### Inventory Data (weekly_inventory.csv)
- `sku`: Product identifier
- `current_stock`: Current inventory level
- `lead_time_days`: Supplier lead time

## 🎛️ Configuration Options

The agent supports extensive configuration through `config.ini`:

- **Analysis Parameters**: Weeks to analyze, thresholds, safety factors
- **Output Settings**: Report formats, file paths, verbosity
- **Performance Tuning**: File size limits, validation rules
- **Business Rules**: Fast/slow mover definitions, critical stock levels

## 🧪 Testing & Quality

- **Unit Tests**: Comprehensive test coverage for all modules
- **Data Validation**: Robust error handling and data quality checks
- **Performance**: Optimized for datasets with thousands of SKUs
- **Reliability**: Production-ready error handling and logging

## 🔄 Workflow Integration

Perfect for integrating into existing business processes:

1. **📤 Export** weekly sales and inventory data from your systems
2. **🔄 Schedule** the agent to run automatically (cron/scheduler)
3. **📧 Distribute** reports to stakeholders via email/slack
4. **📊 Dashboard** integration for real-time insights

## 🎯 Business Impact

**Immediate Value:**
- ✅ Identify top-performing products for investment
- ✅ Flag slow movers before they become dead stock
- ✅ Prevent costly stockouts with early warnings
- ✅ Detect anomalies that indicate market changes
- ✅ Generate executive summaries for quick decisions

**ROI Drivers:**
- 📈 Increased sales from better inventory allocation
- 💰 Reduced carrying costs from slow mover identification
- ⚡ Faster response to market opportunities
- 🎯 Data-driven product portfolio optimization

## 🚀 Ready for Production

This SKU Insights Agent is a complete, enterprise-ready solution that transforms raw sales data into actionable business intelligence. Built with best practices, comprehensive testing, and production-grade error handling, it's ready to deploy in your business environment today.

**🎬 Demo Ready**: Perfect for a 45-60 second demo showing folder structure, sample data, command execution, and comprehensive output as requested in your specifications!

---

*Built with Python 3.8+, Pandas, NumPy, and industry best practices. Fully documented, tested, and ready for deployment.*
