import axios from 'axios';

const API_BASE_URL = 'http://localhost:5000/api'; // Adjust the base URL as needed

export const fetchInsights = async (fileData) => {
    try {
        const response = await axios.post(`${API_BASE_URL}/insights`, fileData);
        return response.data;
    } catch (error) {
        console.error('Error fetching insights:', error);
        throw error;
    }
};

export const getSampleData = async () => {
    try {
        const response = await axios.get(`${API_BASE_URL}/sample-data`);
        return response.data;
    } catch (error) {
        console.error('Error fetching sample data:', error);
        throw error;
    }
};