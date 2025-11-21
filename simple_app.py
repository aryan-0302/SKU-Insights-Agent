#!/usr/bin/env python3
"""
Simple SKU Insights Web Application - Fixed to read real CSV data
"""

from flask import Flask, jsonify, render_template_string
import pandas as pd
import os

app = Flask(__name__)

# HTML Template (same as before)
HTML_TEMPLATE = '''
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>SKU Insights Agent - Project Demo</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 20px;
        }
        
        .container {
            max-width: 1200px;
            margin: 0 auto;
            background: white;
            border-radius: 15px;
            padding: 30px;
            box-shadow: 0 15px 35px rgba(0,0,0,0.1);
        }
        
        .header {
            text-align: center;
            margin-bottom: 40px;
        }
        
        .header h1 {
            color: #333;
            font-size: 2.5em;
            margin-bottom: 10px;
        }
        
        .header p {
            color: #666;
            font-size: 1.2em;
        }
        
        .demo-section {
            background: linear-gradient(45deg, #e8f5e8, #f0f8ff);
            padding: 30px;
            border-radius: 12px;
            margin: 30px 0;
            text-align: center;
        }
        
        .demo-btn {
            background: linear-gradient(45deg, #4CAF50, #45a049);
            color: white;
            padding: 15px 30px;
            border: none;
            border-radius: 8px;
            font-size: 18px;
            cursor: pointer;
            transition: transform 0.2s;
        }
        
        .demo-btn:hover {
            transform: translateY(-2px);
            box-shadow: 0 5px 15px rgba(0,0,0,0.2);
        }
        
        .results {
            display: none;
            background: #f8f9fa;
            padding: 25px;
            border-radius: 10px;
            margin-top: 20px;
        }
        
        .results.show {
            display: block;
        }
        
        .section {
            margin: 25px 0;
            padding: 20px;
            background: #fafafa;
            border-radius: 8px;
        }
        
        .section h3 {
            color: #333;
            margin-bottom: 15px;
            padding-bottom: 10px;
            border-bottom: 2px solid #eee;
        }
        
        .list-item {
            padding: 8px 12px;
            margin: 5px 0;
            background: white;
            border-radius: 6px;
            border-left: 3px solid #2196F3;
        }
        
        .spinner {
            border: 3px solid #f3f3f3;
            border-top: 3px solid #3498db;
            border-radius: 50%;
            width: 40px;
            height: 40px;
            animation: spin 1s linear infinite;
            margin: 20px auto;
        }
        
        @keyframes spin {
            0% { transform: rotate(0deg); }
            100% { transform: rotate(360deg); }
        }
        
        .features {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
            gap: 20px;
            margin: 30px 0;
        }
        
        .feature-card {
            background: white;
            padding: 25px;
            border-radius: 10px;
            text-align: center;
            box-shadow: 0 4px 15px rgba(0,0,0,0.1);
        }
        
        .feature-icon {
            font-size: 2.5em;
            margin-bottom: 15px;
        }
        
        .loading {
            text-align: center;
            color: #666;
        }
        
        .debug-info {
            background: #fff3cd;
            border: 1px solid #ffeaa7;
            border-radius: 5px;
            padding: 10px;
            margin: 10px 0;
            font-family: monospace;
            font-size: 0.9em;
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1> SKU Insights Agent</h1>
            <p>Transform Your Inventory Data into Actionable Business Intelligence</p>
        </div>
        
        <div class="demo-section">
            <h3> Live Demo with Real CSV Data</h3>
            <p>Click below to analyze your actual weekly_sales.csv data</p>
            <button class="demo-btn" onclick="runAnalysis()">Analyze Real Data</button>
            
            <div id="loading" class="loading" style="display: none;">
                <div class="spinner"></div>
                <p>Processing CSV files...</p>
            </div>
            
            <div id="results" class="results">
                <!-- Results will be populated here -->
            </div>
        </div>
        
        <div class="features">
            <div class="feature-card">
                <div class="feature-icon"></div>
                <h3>Real Data Analysis</h3>
                <p>Analyzes your actual weekly_sales.csv and weekly_inventory.csv files</p>
            </div>
            <div class="feature-card">
                <div class="feature-icon"></div>
                <h3>Live Insights</h3>
                <p>Real-time processing of your SKU performance data</p>
            </div>
            <div class="feature-card">
                <div class="feature-icon"></div>
                <h3>Actionable Results</h3>
                <p>Get actual insights based on your business data</p>
            </div>
        </div>
    </div>

    <script>
        function runAnalysis() {
            document.getElementById('loading').style.display = 'block';
            document.getElementById('results').classList.remove('show');
            
            fetch('/api/analyze-csv')
                .then(response => response.json())
                .then(data => {
                    document.getElementById('loading').style.display = 'none';
                    displayResults(data);
                })
                .catch(error => {
                    document.getElementById('loading').style.display = 'none';
                    document.getElementById('results').innerHTML = 
                        '<div class="debug-info">Error: ' + error + '</div>';
                    document.getElementById('results').classList.add('show');
                });
        }
        
        function displayResults(data) {
            const resultsDiv = document.getElementById('results');
            
            let html = '<h3> Real CSV Data Analysis Results</h3>';
            
            // Show debug info if available
            if (data.debug) {
                html += '<div class="debug-info">' + data.debug + '</div>';
            }
            
            // Top Performers
            if (data.top_performers && data.top_performers.length > 0) {
                html += '<div class="section"><h4> Top Performing SKUs</h4>';
                data.top_performers.forEach(item => {
                    html += `<div class="list-item">
                        <strong>${item.sku}</strong>: ${item.units_sold} units, $${item.revenue.toFixed(2)} revenue
                    </div>`;
                });
                html += '</div>';
            }
            
            // Slow Movers
            if (data.slow_movers && data.slow_movers.length > 0) {
                html += '<div class="section"><h4> Slow Moving Items</h4>';
                data.slow_movers.forEach(item => {
                    html += `<div class="list-item">
                        <strong>${item.sku}</strong>: ${item.units_sold} units sold
                    </div>`;
                });
                html += '</div>';
            }
            
            // Summary Stats
            if (data.summary_stats) {
                html += '<div class="section"><h4>Summary Statistics</h4>';
                html += `<div class="list-item">Total Revenue: $${data.summary_stats.total_revenue.toFixed(2)}</div>`;
                html += `<div class="list-item">Total Units Sold: ${data.summary_stats.total_units}</div>`;
                html += `<div class="list-item">Unique SKUs: ${data.summary_stats.unique_skus}</div>`;
                html += `<div class="list-item">Date Range: ${data.summary_stats.date_range}</div>`;
                html += '</div>';
            }
            
            // Recommendations
            if (data.recommendations && data.recommendations.length > 0) {
                html += '<div class="section"><h4>Recommendations</h4>';
                data.recommendations.forEach(rec => {
                    html += `<div class="list-item">${rec}</div>`;
                });
                html += '</div>';
            }
            
            resultsDiv.innerHTML = html;
            resultsDiv.classList.add('show');
        }
    </script>
</body>
</html>
'''

@app.route('/')
def index():
    """Main dashboard page"""
    return render_template_string(HTML_TEMPLATE)

@app.route('/api/analyze-csv')
def analyze_csv():
    """Analyze real CSV data without complex imports"""
    try:
        debug_info = []
        
        # Check if CSV files exist
        sales_file = 'sample_data/weekly_sales.csv'
        inventory_file = 'sample_data/weekly_inventory.csv'
        
        if not os.path.exists(sales_file):
            return jsonify({
                'error': f'Sales file not found: {sales_file}',
                'debug': f'Current directory: {os.getcwd()}'
            })
        
        debug_info.append(f'Loading sales data from: {sales_file}')
        
        # Load sales data
        sales_df = pd.read_csv(sales_file)
        debug_info.append(f'Sales data loaded: {len(sales_df)} rows, columns: {list(sales_df.columns)}')
        
        # Basic analytics without complex imports
        
        # 1. Top Performers by Revenue
        sales_df['revenue'] = sales_df['units_sold'] * sales_df['price']
        top_performers = sales_df.groupby('sku').agg({
            'units_sold': 'sum',
            'revenue': 'sum'
        }).reset_index().sort_values('revenue', ascending=False).head(5)
        
        top_performers_list = []
        for _, row in top_performers.iterrows():
            top_performers_list.append({
                'sku': row['sku'],
                'units_sold': int(row['units_sold']),
                'revenue': float(row['revenue'])
            })
        
        # 2. Slow Movers (bottom 30% by units sold)
        sku_totals = sales_df.groupby('sku')['units_sold'].sum().reset_index()
        threshold = sku_totals['units_sold'].quantile(0.3)
        slow_movers = sku_totals[sku_totals['units_sold'] <= threshold]
        
        slow_movers_list = []
        for _, row in slow_movers.iterrows():
            slow_movers_list.append({
                'sku': row['sku'],
                'units_sold': int(row['units_sold'])
            })
        
        # 3. Summary Statistics
        summary_stats = {
            'total_revenue': float(sales_df['revenue'].sum()),
            'total_units': int(sales_df['units_sold'].sum()),
            'unique_skus': int(sales_df['sku'].nunique()),
            'date_range': f"{sales_df['week_start'].min()} to {sales_df['week_start'].max()}"
        }
        
        # 4. Basic Recommendations
        recommendations = []
        if top_performers_list:
            top_sku = top_performers_list[0]['sku']
            recommendations.append(f" Focus marketing efforts on top performer: {top_sku}")
        
        if slow_movers_list:
            recommendations.append(f"Review pricing strategy for {len(slow_movers_list)} slow-moving SKUs")
        
        recommendations.append(f"Total revenue opportunity: ${summary_stats['total_revenue']:,.2f}")
        
        debug_info.append('Analysis completed successfully')
        
        return jsonify({
            'top_performers': top_performers_list,
            'slow_movers': slow_movers_list,
            'summary_stats': summary_stats,
            'recommendations': recommendations,
            'debug': ' | '.join(debug_info)
        })
        
    except Exception as e:
        return jsonify({
            'error': str(e),
            'debug': f'Error occurred: {str(e)} | Current directory: {os.getcwd()}'
        })

if __name__ == '__main__':
    print(" Starting SKU Insights Agent - Real CSV Analysis...")
    print(" Will analyze files in sample_data/ directory")
    print(" Open your browser to: http://127.0.0.1:8000")
    print("Press Ctrl+C to stop")
    app.run(debug=True, host='127.0.0.1', port=8000)