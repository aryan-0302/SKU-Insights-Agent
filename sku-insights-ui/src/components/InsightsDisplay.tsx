import React from 'react';

interface InsightsDisplayProps {
    insightsData: {
        totalSales: number;
        totalInventory: number;
        salesTrends: Array<{ week: string; sales: number }>;
    };
}

const InsightsDisplay: React.FC<InsightsDisplayProps> = ({ insightsData }) => {
    return (
        <div className="insights-display">
            <h2>SKU Insights Analysis</h2>
            <div className="summary">
                <p>Total Sales: ${insightsData.totalSales.toFixed(2)}</p>
                <p>Total Inventory: {insightsData.totalInventory}</p>
            </div>
            <h3>Sales Trends</h3>
            <ul>
                {insightsData.salesTrends.map((trend, index) => (
                    <li key={index}>
                        Week: {trend.week}, Sales: ${trend.sales.toFixed(2)}
                    </li>
                ))}
            </ul>
        </div>
    );
};

export default InsightsDisplay;