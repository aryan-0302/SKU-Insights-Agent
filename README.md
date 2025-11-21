# SKU Insights Agent

Small, production-minded agent that analyzes SKU-level weekly sales and inventory data to provide actionable insights.

## What it does
- Identifies top performers (fast movers)
- Detects slow movers / potential dead stock
- Flags SKUs at stockout risk (simple heuristic)
- Detects abnormal dips/spikes in weekly sales
- Produces a concise text summary suitable for emailing or pasting into reports

## Quickstart

1. Create a virtualenv and install dependencies:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

2. Run the agent with the sample data:

```bash
python src/run_agent.py --file sample_data/weekly_sales.csv --inventory sample_data/weekly_inventory.csv
```

3. Output is printed to the console and also written to `out/sku_insights_summary.txt`.

## CSV Formats

### weekly_sales.csv columns:
- `week_start`: YYYY-MM-DD (Monday of week)
- `sku`: string identifier
- `units_sold`: integer
- `price`: float
- `channel`: string (optional)

### weekly_inventory.csv columns:
- `sku`: string identifier  
- `current_stock`: integer
- `lead_time_days`: integer

## Project Structure

```
SKU Insights Agent/
├── src/
│   ├── __init__.py
│   ├── run_agent.py          # Main entry point
│   ├── data_loader.py        # CSV loading and validation
│   ├── analytics.py          # Core analysis functions
│   ├── insights_generator.py # Text summary generation
│   └── utils.py             # Utility functions
├── sample_data/
│   ├── weekly_sales.csv
│   └── weekly_inventory.csv
├── out/                      # Output directory
├── tests/                    # Unit tests
├── requirements.txt
└── README.md
```

## Sample Output

The agent produces insights like:

```
SKU INSIGHTS SUMMARY - Generated on 2025-11-20

TOP PERFORMERS (Last 4 weeks):
- SKU_A001: 2,450 units sold (avg 612/week)
- SKU_B102: 1,890 units sold (avg 473/week)
- SKU_C203: 1,567 units sold (avg 392/week)

SLOW MOVERS (< 10 units/week):
- SKU_X901: 3 units sold in 4 weeks
- SKU_Y802: 7 units sold in 4 weeks

STOCKOUT RISKS:
- SKU_A001: 45 days stock remaining (lead time: 14 days)
- SKU_B102: 23 days stock remaining (lead time: 21 days)

ANOMALIES DETECTED:
- SKU_C203: 67% drop in week of 2025-11-11
- SKU_D304: 134% spike in week of 2025-11-18
```

## Demo Notes

Record a 45-60s demo showing:
- Folder and sample CSV
- Run command
- Agent output (top SKUs, slow movers, stockout risks)
