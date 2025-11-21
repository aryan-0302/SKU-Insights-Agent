"""
Insights generation and report formatting for the SKU Insights Agent.
"""

import pandas as pd
from datetime import datetime
from typing import List, Dict, Optional


class InsightsGenerator:
    """Generates human-readable insights and reports from analytics data."""
    
    def __init__(self):
        self.report_timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    def generate_full_report(self, 
                           top_performers: pd.DataFrame,
                           slow_movers: pd.DataFrame,
                           stockout_risks: pd.DataFrame,
                           anomalies: pd.DataFrame,
                           analysis_weeks: int = 4) -> str:
        """
        Generate a comprehensive insights report.
        
        Args:
            top_performers: DataFrame with top performing SKUs
            slow_movers: DataFrame with slow-moving SKUs
            stockout_risks: DataFrame with stockout risk analysis
            anomalies: DataFrame with detected anomalies
            analysis_weeks: Number of weeks analyzed
            
        Returns:
            Formatted report string
        """
        report_lines = []
        
        # Header
        report_lines.extend([
            "=" * 60,
            f"SKU INSIGHTS SUMMARY - Generated on {self.report_timestamp}",
            "=" * 60,
            ""
        ])
        
        # Top performers section
        report_lines.extend(self._format_top_performers(top_performers, analysis_weeks))
        report_lines.append("")
        
        # Slow movers section
        report_lines.extend(self._format_slow_movers(slow_movers, analysis_weeks))
        report_lines.append("")
        
        # Stockout risks section
        report_lines.extend(self._format_stockout_risks(stockout_risks))
        report_lines.append("")
        
        # Anomalies section
        report_lines.extend(self._format_anomalies(anomalies))
        report_lines.append("")
        
        # Footer with summary
        report_lines.extend(self._generate_summary_footer(
            top_performers, slow_movers, stockout_risks, anomalies
        ))
        
        return "\n".join(report_lines)
    
    def _format_top_performers(self, df: pd.DataFrame, weeks: int) -> List[str]:
        """Format top performers section."""
        lines = [f"🏆 TOP PERFORMERS (Last {weeks} weeks):"]
        
        if df.empty:
            lines.append("   No top performers identified.")
            return lines
        
        for _, row in df.iterrows():
            units = int(row['units_sold'])
            avg_per_week = row['avg_units_per_week']
            revenue = row['revenue'] if 'revenue' in row else 0
            
            line = f"   • {row['sku']}: {units:,} units sold (avg {avg_per_week:.0f}/week"
            if revenue > 0:
                line += f", ${revenue:,.0f} revenue"
            line += ")"
            lines.append(line)
        
        return lines
    
    def _format_slow_movers(self, df: pd.DataFrame, weeks: int) -> List[str]:
        """Format slow movers section."""
        lines = [f"🐌 SLOW MOVERS (< 10 units/week in last {weeks} weeks):"]
        
        if df.empty:
            lines.append("   No slow movers identified.")
            return lines
        
        for _, row in df.iterrows():
            units = int(row['units_sold'])
            avg_per_week = row['avg_units_per_week']
            lines.append(f"   • {row['sku']}: {units} units sold ({avg_per_week:.1f}/week avg)")
        
        return lines
    
    def _format_stockout_risks(self, df: pd.DataFrame) -> List[str]:
        """Format stockout risks section."""
        lines = ["⚠️  STOCKOUT RISKS:"]
        
        if df.empty:
            lines.append("   No immediate stockout risks identified.")
            return lines
        
        for _, row in df.iterrows():
            days_remaining = row['days_of_stock_remaining']
            lead_time = int(row['lead_time_days'])
            current_stock = int(row['current_stock'])
            
            lines.append(f"   • {row['sku']}: {days_remaining:.0f} days stock remaining "
                        f"(lead time: {lead_time} days, current: {current_stock} units)")
        
        return lines
    
    def _format_anomalies(self, df: pd.DataFrame) -> List[str]:
        """Format anomalies section."""
        lines = ["📊 SALES ANOMALIES DETECTED:"]
        
        if df.empty:
            lines.append("   No significant anomalies detected.")
            return lines
        
        # Show up to 10 most significant anomalies
        for _, row in df.head(10).iterrows():
            week_str = row['week_start'].strftime("%Y-%m-%d")
            pct_change = row['pct_change']
            anomaly_type = "📈 spike" if row['anomaly_type'] == 'spike' else "📉 dip"
            
            lines.append(f"   • {row['sku']}: {abs(pct_change):.0f}% {anomaly_type} "
                        f"in week of {week_str} ({int(row['units_sold'])} units)")
        
        if len(df) > 10:
            lines.append(f"   ... and {len(df) - 10} more anomalies")
        
        return lines
    
    def _generate_summary_footer(self, 
                               top_performers: pd.DataFrame,
                               slow_movers: pd.DataFrame,
                               stockout_risks: pd.DataFrame,
                               anomalies: pd.DataFrame) -> List[str]:
        """Generate summary footer with key metrics."""
        lines = [
            "=" * 60,
            "📋 SUMMARY:",
            f"   • {len(top_performers)} top performers identified",
            f"   • {len(slow_movers)} slow movers requiring attention",
            f"   • {len(stockout_risks)} SKUs at stockout risk",
            f"   • {len(anomalies)} sales anomalies detected",
            ""
        ]
        
        # Add recommendations
        recommendations = self._generate_recommendations(
            top_performers, slow_movers, stockout_risks, anomalies
        )
        if recommendations:
            lines.extend(["💡 RECOMMENDATIONS:"] + recommendations + [""])
        
        lines.extend([
            f"Generated by SKU Insights Agent on {self.report_timestamp}",
            "=" * 60
        ])
        
        return lines
    
    def _generate_recommendations(self,
                                top_performers: pd.DataFrame,
                                slow_movers: pd.DataFrame,
                                stockout_risks: pd.DataFrame,
                                anomalies: pd.DataFrame) -> List[str]:
        """Generate actionable recommendations based on analysis."""
        recommendations = []
        
        if not stockout_risks.empty:
            urgent_risks = stockout_risks[stockout_risks['days_of_stock_remaining'] < 14]
            if not urgent_risks.empty:
                recommendations.append("   • 🚨 URGENT: Reorder stock for SKUs with <14 days remaining")
        
        if not slow_movers.empty:
            recommendations.append("   • Consider promotional activities for slow-moving SKUs")
            recommendations.append("   • Review pricing strategy for underperforming products")
        
        if not top_performers.empty:
            recommendations.append("   • Ensure adequate stock levels for top performers")
            recommendations.append("   • Consider expanding marketing for high-performing SKUs")
        
        if not anomalies.empty:
            spikes = anomalies[anomalies['anomaly_type'] == 'spike']
            dips = anomalies[anomalies['anomaly_type'] == 'dip']
            
            if not spikes.empty:
                recommendations.append("   • Investigate recent spikes - potential demand drivers to replicate")
            
            if not dips.empty:
                recommendations.append("   • Investigate recent dips - identify and address root causes")
        
        return recommendations
    
    def generate_executive_summary(self,
                                 top_performers: pd.DataFrame,
                                 slow_movers: pd.DataFrame,
                                 stockout_risks: pd.DataFrame) -> str:
        """
        Generate a concise executive summary for leadership.
        
        Returns:
            Brief executive summary string
        """
        lines = [
            f"SKU Performance Executive Summary - {datetime.now().strftime('%Y-%m-%d')}",
            "",
            f"• {len(top_performers)} high-performing SKUs driving significant volume",
            f"• {len(slow_movers)} SKUs underperforming and requiring intervention",
            f"• {len(stockout_risks)} SKUs at immediate stockout risk",
            ""
        ]
        
        if not stockout_risks.empty:
            urgent_count = len(stockout_risks[stockout_risks['days_of_stock_remaining'] < 14])
            if urgent_count > 0:
                lines.append(f"⚠️  {urgent_count} SKUs require URGENT reordering (< 14 days stock)")
        
        return "\n".join(lines)
