# Changelog

## [1.0.0] - 2025-11-20

### Added
- Initial release of SKU Insights Agent
- Core analytics engine with support for:
  - Top performer identification
  - Slow mover detection
  - Stockout risk analysis
  - Sales anomaly detection
- Data loading and validation for CSV files
- Comprehensive report generation
- Interactive Jupyter notebook for analysis
- Complete test suite
- Sample data for testing
- Setup scripts and documentation

### Features
- **Data Loading**: Robust CSV loading with validation
- **Analytics**: 
  - Top N performers by units sold
  - Slow movers below configurable threshold
  - Stockout risk based on velocity and lead times
  - Anomaly detection using statistical analysis
- **Reporting**: 
  - Text-based summary reports
  - Executive summaries
  - Actionable recommendations
- **Flexibility**: 
  - Configurable analysis parameters
  - Multiple output formats
  - Command-line interface

### Technical Details
- Python 3.8+ compatibility
- Pandas for data manipulation
- NumPy for numerical computations
- Matplotlib/Seaborn for visualizations (in notebook)
- Comprehensive error handling and validation

### Sample Data
- 75 sales records across 5 weeks
- 25 inventory records
- Realistic SKU performance patterns
- Demonstrates all agent capabilities
