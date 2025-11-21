import React, { useState } from 'react';

const FileUpload: React.FC = () => {
    const [file, setFile] = useState<File | null>(null);
    const [error, setError] = useState<string | null>(null);

    const handleFileChange = (event: React.ChangeEvent<HTMLInputElement>) => {
        const selectedFile = event.target.files?.[0];
        if (selectedFile && selectedFile.type === 'text/csv') {
            setFile(selectedFile);
            setError(null);
        } else {
            setError('Please upload a valid CSV file.');
        }
    };

    const handleUpload = async () => {
        if (!file) {
            setError('No file selected for upload.');
            return;
        }

        const formData = new FormData();
        formData.append('file', file);

        try {
            const response = await fetch('/api/upload', {
                method: 'POST',
                body: formData,
            });

            if (!response.ok) {
                throw new Error('File upload failed.');
            }

            // Handle successful upload (e.g., navigate to results page)
            console.log('File uploaded successfully');
        } catch (error) {
            setError(error.message);
        }
    };

    return (
        <div className="file-upload">
            <h2>Upload CSV File</h2>
            <input type="file" accept=".csv" onChange={handleFileChange} />
            {error && <p className="error">{error}</p>}
            <button onClick={handleUpload}>Upload</button>
        </div>
    );
};

export default FileUpload;