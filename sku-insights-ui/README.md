# SKU Insights UI

## Overview
The SKU Insights UI is a web application designed to provide insights into SKU data through an intuitive interface. Users can upload CSV files containing sales and inventory data, which the application processes to generate meaningful insights.

## Features
- **File Upload**: Users can easily upload CSV files for analysis.
- **Dashboard**: A central interface for navigating through insights and results.
- **Results Display**: Presents the analysis results in a user-friendly format.
- **Loading Indicator**: Provides feedback during data processing.

## Project Structure
```
sku-insights-ui
├── src
│   ├── components
│   │   ├── Dashboard.tsx
│   │   ├── FileUpload.tsx
│   │   ├── InsightsDisplay.tsx
│   │   ├── LoadingSpinner.tsx
│   │   └── index.ts
│   ├── pages
│   │   ├── Home.tsx
│   │   └── Results.tsx
│   ├── services
│   │   ├── api.ts
│   │   └── fileUpload.ts
│   ├── types
│   │   └── index.ts
│   ├── styles
│   │   ├── globals.css
│   │   └── components.css
│   ├── App.tsx
│   ├── main.tsx
│   └── vite-env.d.ts
├── public
│   ├── index.html
│   └── favicon.ico
├── package.json
├── tsconfig.json
└── vite.config.ts
```

## Installation
1. Clone the repository:
   ```
   git clone <repository-url>
   cd sku-insights-ui
   ```
2. Install dependencies:
   ```
   npm install
   ```
3. Start the development server:
   ```
   npm run dev
   ```

## Usage
- Navigate to the home page to upload your CSV files.
- After uploading, view the results on the results page.
- Use the dashboard to explore different insights generated from the data.

## Contributing
Contributions are welcome! Please open an issue or submit a pull request for any enhancements or bug fixes.

## License
This project is licensed under the MIT License. See the LICENSE file for details.