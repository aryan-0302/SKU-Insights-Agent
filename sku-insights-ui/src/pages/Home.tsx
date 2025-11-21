import React from 'react';
import FileUpload from '../components/FileUpload';
import Dashboard from '../components/Dashboard';

const Home: React.FC = () => {
    return (
        <div className="home-container">
            <h1>Welcome to SKU Insights Agent</h1>
            <p>
                This application allows you to upload your sales and inventory data
                to gain valuable insights into your SKU performance.
            </p>
            <FileUpload />
            <Dashboard />
        </div>
    );
};

export default Home;