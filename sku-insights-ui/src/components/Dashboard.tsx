import React from 'react';
import FileUpload from './FileUpload';
import InsightsDisplay from './InsightsDisplay';
import LoadingSpinner from './LoadingSpinner';

const Dashboard: React.FC = () => {
    const [data, setData] = React.useState<any>(null);
    const [loading, setLoading] = React.useState<boolean>(false);

    const handleFileUpload = async (file: File) => {
        setLoading(true);
        // Logic to handle file upload and data fetching
        // Example: const result = await uploadFile(file);
        // setData(result);
        setLoading(false);
    };

    return (
        <div className="dashboard">
            <h1>SKU Insights Dashboard</h1>
            <FileUpload onFileUpload={handleFileUpload} />
            {loading && <LoadingSpinner />}
            {data && <InsightsDisplay data={data} />}
        </div>
    );
};

export default Dashboard;