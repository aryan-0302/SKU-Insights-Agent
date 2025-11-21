"""
Flask API backend for SKU Insights Agent
Provides REST endpoints for the web interface
"""

from flask import Flask, request, jsonify, render_template, send_from_directory
from flask_cors import CORS
import os
import sys
import pandas as pd
import tempfile
import json
from datetime import datetime
import traceback

# Add the src directory to path for imports
current_dir = os.path.dirname(os.path.abspath(__file__))
src_path = os.path.join(current_dir, 'src')
sys.path.append(src_path)

from data_loader import DataLoader
from analytics import SKUAnalytics
from insights_generator import InsightsGenerator

app = Flask(__name__)
CORS(app)

# Configure upload folder
UPLOAD_FOLDER = 'uploads'
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

@app.route('/')
def index():
    """Serve the AI agent dashboard"""
    return render_template('ai_dashboard.html')

@app.route('/basic')
def basic_dashboard():
    """Serve the basic dashboard"""
    return render_template('dashboard.html')

@app.route('/api/analyze', methods=['POST'])
def analyze_data():
    """API endpoint to analyze uploaded CSV files"""
    try:
        # Check if files are present
        if 'sales_file' not in request.files or 'inventory_file' not in request.files:
            return jsonify({
                'error': 'Both sales_file and inventory_file are required'
            }), 400
        
        sales_file = request.files['sales_file']
        inventory_file = request.files['inventory_file']
        
        # Check if files have names
        if sales_file.filename == '' or inventory_file.filename == '':
            return jsonify({
                'error': 'Please select both CSV files'
            }), 400
        
        # Save uploaded files temporarily
        sales_path = os.path.join(app.config['UPLOAD_FOLDER'], 'temp_sales.csv')
        inventory_path = os.path.join(app.config['UPLOAD_FOLDER'], 'temp_inventory.csv')
        
        sales_file.save(sales_path)
        inventory_file.save(inventory_path)
        
        # Load and validate data
        loader = DataLoader()
        sales_df = loader.load_sales_data(sales_path)
        inventory_df = loader.load_inventory_data(inventory_path)
        
        # Perform analytics
        analytics = SKUAnalytics(sales_df, inventory_df)
        
        weeks = int(request.form.get('weeks', 4))
        top_n = int(request.form.get('top_n', 5))
        
        top_performers = analytics.get_top_performers(n=top_n, weeks=weeks)
        slow_movers = analytics.get_slow_movers(threshold_units_per_week=10, weeks=weeks)
        stockout_risks = analytics.get_stockout_risks()
        anomalies = analytics.detect_anomalies()
        
        # Generate summary statistics
        summary_stats = analytics.get_summary_stats()
        
        # Convert DataFrames to dictionaries for JSON serialization
        results = {
            'summary_stats': summary_stats,
            'top_performers': top_performers.to_dict('records') if not top_performers.empty else [],
            'slow_movers': slow_movers.to_dict('records') if not slow_movers.empty else [],
            'stockout_risks': stockout_risks.to_dict('records') if not stockout_risks.empty else [],
            'anomalies': anomalies.to_dict('records') if not anomalies.empty else [],
            'analysis_metadata': {
                'analysis_date': datetime.now().isoformat(),
                'weeks_analyzed': weeks,
                'total_sales_records': len(sales_df),
                'total_inventory_records': len(inventory_df),
                'unique_skus': sales_df['sku'].nunique(),
                'date_range': f"{sales_df['week_start'].min()} to {sales_df['week_start'].max()}"
            }
        }
        
        # Clean up temporary files
        os.remove(sales_path)
        os.remove(inventory_path)
        
        return jsonify(results)
        
    except Exception as e:
        # Clean up temporary files on error
        try:
            os.remove(sales_path)
            os.remove(inventory_path)
        except:
            pass
        
        return jsonify({
            'error': f'Analysis failed: {str(e)}',
            'traceback': traceback.format_exc()
        }), 500

@app.route('/api/sample-analysis')
def sample_analysis():
    """Get analysis results using sample data - reads from CSV files"""
    try:
        # Path to your real CSV files
        sample_sales_path = os.path.join(current_dir, 'sample_data', 'weekly_sales.csv')
        sample_inventory_path = os.path.join(current_dir, 'sample_data', 'weekly_inventory.csv')
        
        # Check if files exist
        if not os.path.exists(sample_sales_path):
            return jsonify({'error': f'Sample sales file not found at {sample_sales_path}'}), 404
        
        # Read CSV files directly
        sales_df = pd.read_csv(sample_sales_path)
        
        # Try to load inventory data
        inventory_df = pd.DataFrame()
        if os.path.exists(sample_inventory_path):
            try:
                inventory_df = pd.read_csv(sample_inventory_path)
            except:
                pass  # Continue without inventory data
        
        # Simple analytics without complex imports
        sales_df['revenue'] = sales_df['units_sold'] * sales_df['price']
        
        # Top performers
        top_performers = sales_df.groupby('sku').agg({
            'units_sold': 'sum',
            'revenue': 'sum'
        }).reset_index().sort_values('revenue', ascending=False).head(5)
        
        # Slow movers
        sku_totals = sales_df.groupby('sku')['units_sold'].sum().reset_index()
        threshold = sku_totals['units_sold'].quantile(0.3)
        slow_movers = sku_totals[sku_totals['units_sold'] <= threshold]
        
        results = {
            'summary_stats': {
                'total_revenue': float(sales_df['revenue'].sum()),
                'total_units': int(sales_df['units_sold'].sum()),
                'unique_skus': int(sales_df['sku'].nunique()),
                'total_sales_records': len(sales_df),
                'date_range': f"{sales_df['week_start'].min()} to {sales_df['week_start'].max()}"
            },
            'top_performers': [
                {
                    'sku': row['sku'],
                    'units_sold': int(row['units_sold']),
                    'revenue': float(row['revenue'])
                }
                for _, row in top_performers.iterrows()
            ],
            'slow_movers': [
                {
                    'sku': row['sku'],
                    'units_sold': int(row['units_sold'])
                }
                for _, row in slow_movers.iterrows()
            ],
            'stockout_risks': [],  # Would need inventory analysis
            'anomalies': [],       # Would need time series analysis
            'analysis_metadata': {
                'analysis_date': datetime.now().isoformat(),
                'is_sample_data': True,
                'data_source': 'Real CSV files'
            }
        }
        
        return jsonify(results)
        
    except Exception as e:
        return jsonify({
            'error': f'Sample analysis failed: {str(e)}',
            'traceback': traceback.format_exc()
        }), 500






@app.route('/demo')
def demo():
    """Demo endpoint using REAL CSV data - no hardcoding"""
    try:
        # Use actual CSV files
        sample_sales_path = os.path.join(current_dir, 'sample_data', 'weekly_sales.csv')
        sample_inventory_path = os.path.join(current_dir, 'sample_data', 'weekly_inventory.csv')
        
        # Check if CSV files exist
        if not os.path.exists(sample_sales_path):
            return jsonify({
                'success': False, 
                'error': f'CSV file not found: {sample_sales_path}',
                'debug': f'Current directory: {current_dir}'
            })
        
        # Read CSV files directly with pandas
        sales_df = pd.read_csv(sample_sales_path)
        
        # Load inventory if exists, otherwise create empty DataFrame
        inventory_df = pd.DataFrame()
        if os.path.exists(sample_inventory_path):
            inventory_df = pd.read_csv(sample_inventory_path)
        
        # Perform REAL analysis on CSV data
        
        # 1. Calculate revenue
        sales_df['revenue'] = sales_df['units_sold'] * sales_df['price']
        
        # 2. Top Performers (by revenue)
        top_performers = sales_df.groupby('sku').agg({
            'units_sold': 'sum',
            'revenue': 'sum'
        }).reset_index().sort_values('revenue', ascending=False).head(5)
        
        top_performers_list = [
            {
                'sku': row['sku'], 
                'units_sold': int(row['units_sold']), 
                'revenue': float(row['revenue'])
            }
            for _, row in top_performers.iterrows()
        ]
        
        # 3. Slow Movers (bottom 30% by units sold)
        sku_totals = sales_df.groupby('sku')['units_sold'].sum().reset_index()
        threshold = sku_totals['units_sold'].quantile(0.3)
        slow_movers = sku_totals[sku_totals['units_sold'] <= threshold]
        
        slow_movers_list = [
            {
                'sku': row['sku'], 
                'units_sold': int(row['units_sold'])
            }
            for _, row in slow_movers.iterrows()
        ]
        
        # 4. Basic Anomaly Detection (week-over-week changes > 50%)
        anomalies = []
        for sku in sales_df['sku'].unique():
            sku_data = sales_df[sales_df['sku'] == sku].sort_values('week_start')
            if len(sku_data) > 1:
                for i in range(1, len(sku_data)):
                    prev_sales = sku_data.iloc[i-1]['units_sold']
                    curr_sales = sku_data.iloc[i]['units_sold']
                    if prev_sales > 0:
                        pct_change = ((curr_sales - prev_sales) / prev_sales) * 100
                        if abs(pct_change) > 50:  # 50% change threshold
                            week = sku_data.iloc[i]['week_start']
                            anomalies.append(f"{sku}: {pct_change:+.1f}% change on {week}")
        
        # 5. Generate recommendations based on real data
        recommendations = []
        if top_performers_list:
            top_sku = top_performers_list[0]['sku']
            top_revenue = top_performers_list[0]['revenue']
            recommendations.append(f" Focus on top performer {top_sku} (${top_revenue:,.2f} revenue)")
        
        if slow_movers_list:
            recommendations.append(f" Review {len(slow_movers_list)} slow-moving SKUs for promotion opportunities")
        
        if anomalies:
            recommendations.append(f" Investigate {len(anomalies)} sales anomalies for root causes")
        
        # 6. Summary statistics from real data
        total_revenue = float(sales_df['revenue'].sum())
        total_units = int(sales_df['units_sold'].sum())
        unique_skus = int(sales_df['sku'].nunique())
        
        recommendations.append(f" Total revenue analyzed: ${total_revenue:,.2f}")
        
        # Return REAL results from CSV analysis
        results = {
            'success': True,
            'results': {
                'top_performers': top_performers_list,
                'slow_movers': slow_movers_list,
                'anomalies': anomalies,
                'recommendations': recommendations,
                'summary_stats': {
                    'total_revenue': total_revenue,
                    'total_units': total_units,
                    'unique_skus': unique_skus,
                    'date_range': f"{sales_df['week_start'].min()} to {sales_df['week_start'].max()}"
                },
                'debug': f"Analyzed {len(sales_df)} records from real CSV files"
            }
        }
        
        return jsonify(results)
        
    except Exception as e:
        return jsonify({
            'success': False, 
            'error': str(e),
            'traceback': traceback.format_exc()
        })

@app.route('/api/intelligent-agent')
def intelligent_agent():
    """INTELLIGENT AI AGENT - Real ML forecasting and autonomous actions"""
    try:
        from intelligent_agent import IntelligentSKUAgent
        
        # Load CSV files
        sample_sales_path = os.path.join(current_dir, 'sample_data', 'weekly_sales.csv')
        sample_inventory_path = os.path.join(current_dir, 'sample_data', 'weekly_inventory.csv')
        
        if not os.path.exists(sample_sales_path):
            return jsonify({'error': f'CSV file not found: {sample_sales_path}'}), 404
        
        sales_df = pd.read_csv(sample_sales_path)
        inventory_df = pd.DataFrame()
        if os.path.exists(sample_inventory_path):
            inventory_df = pd.read_csv(sample_inventory_path)
        
        # Initialize and run intelligent agent
        agent = IntelligentSKUAgent()
        agent_results = agent.analyze_and_act(sales_df, inventory_df)
        
        # Generate executive summary
        executive_summary = agent.generate_executive_summary(agent_results)
        agent_status = agent.get_agent_status()
        
        return jsonify({
            'success': True,
            'agent_type': 'INTELLIGENT_AI_AGENT_v2.0',
            'agent_results': agent_results,
            'executive_summary': executive_summary,
            'agent_status': agent_status,
            'timestamp': datetime.now().isoformat()
        })
        
    except Exception as e:
        return jsonify({
            'error': f'Intelligent agent failed: {str(e)}',
            'traceback': traceback.format_exc()
        }), 500

@app.route('/api/agent-status')
def agent_status():
    """Get current agent status and capabilities"""
    try:
        from intelligent_agent import IntelligentSKUAgent
        agent = IntelligentSKUAgent()
        return jsonify(agent.get_agent_status())
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
