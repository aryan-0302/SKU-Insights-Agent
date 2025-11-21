import axios from 'axios';

const API_URL = 'http://your-backend-api-url.com/upload';

export const uploadFile = async (file: File): Promise<any> => {
    const formData = new FormData();
    formData.append('file', file);

    try {
        const response = await axios.post(API_URL, formData, {
            headers: {
                'Content-Type': 'multipart/form-data',
            },
        });
        return response.data;
    } catch (error) {
        throw new Error(`File upload failed: ${error.response?.data?.message || error.message}`);
    }
};