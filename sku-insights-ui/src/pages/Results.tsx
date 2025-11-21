import React from 'react';
import { useLocation } from 'react-router-dom';
import InsightsDisplay from '../components/InsightsDisplay';

const Results: React.FC = () => {
    const location = useLocation();
    const { insightsData } = location.state || { insightsData: null };

    return (
        <div className="results-page">
            <h1>Analysis Results</h1>
            {insightsData ? (
                <InsightsDisplay data={insightsData} />
            ) : (
                <p>No insights data available. Please upload files to see results.</p>
            )}
        </div>
    );
};

export default Results;