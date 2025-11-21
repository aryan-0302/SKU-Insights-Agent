export type FileUploadProps = {
    onFileUpload: (file: File) => void;
};

export type InsightsDisplayProps = {
    data: any; // Replace 'any' with a more specific type based on the data structure
};

export type DashboardProps = {
    insights: any; // Replace 'any' with a more specific type based on the insights structure
};

export type ApiResponse<T> = {
    success: boolean;
    data: T;
    message?: string;
};