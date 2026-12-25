# DataSage – AI Data Analyst

**DataSage** is an AI-powered data analysis application built using Python. It helps users upload datasets, explore data, generate visualisations, identify data quality issues, and ask questions about their data using a local AI model.

## Features

- **Dataset Upload:** Supports CSV and Excel files.
- **Data Preview:** View uploaded datasets easily.
- **Statistical Analysis:** Get descriptive statistics and dataset summaries.
- **Interactive Visualisations:** Generate charts to understand data.
- **Data Quality Checker:** Identify missing values and potential data issues.
- **Automatic Insights:** Discover useful information from datasets.
- **AI Assistant:** Ask questions about your data using a locally running LLM.
- **Downloadable Reports:** Export statistical reports as CSV files.
- **Interactive Dashboard:** Explore features through a user-friendly interface.

## Technologies Used

- Python
- Streamlit
- Pandas
- Plotly
- Ollama
- Llama 3.2 (1B)

## Project Structure

```text
DataSage/
│
├── app.py
├── test_ai.py
├── sample_sales.csv
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/bhavyadosapati22-stack/DataSage-AI-Data-Analyst.git
```

### 2. Open the project folder

```bash
cd DataSage-AI-Data-Analyst
```

### 3. Create a virtual environment

```bash
py -m venv .venv
```

### 4. Activate the environment

Windows:

```bash
.venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Install and start Ollama

Install Ollama, then download the model:

```bash
ollama run llama3.2:1b
```

### 7. Run the application

```bash
streamlit run app.py
```
## Application Screenshots

### Dashboard
![DataSage Dashboard](screenshots/dashboard.png)

### Data Analysis
![Data Analysis](screenshots/analysis.png)

### Data Visualisation
![Data Visualisation](screenshots/visualisation.png)

### AI Assistant
![AI Assistant](screenshots/ai-assistant.png)
## Sample Dataset

The project includes `sample_sales.csv` to test the data analysis and visualisation features.

## Future Improvements

- More advanced AI-powered data analysis.
- Support for additional file formats.
- Improved automated insights.
- Enhanced data visualisation options.

## Author

**Bhavya Dosapati**

Developed as an AI/ML learning project.