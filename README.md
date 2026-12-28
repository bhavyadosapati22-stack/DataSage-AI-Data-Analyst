# 📊 DataSage – AI Data Analyst

**DataSage** is an AI-powered data analysis application built using Python. It enables users to upload datasets, explore statistical information, generate visualisations, identify data quality issues, and ask questions about their data using a locally running Large Language Model (LLM).

The project combines traditional data analysis techniques with local AI integration to make data exploration easier and more accessible.

## ✨ Features

- **Dataset Upload:** Supports CSV and Excel files.
- **Data Preview:** View uploaded datasets.
- **Statistical Analysis:** Generate descriptive statistics and dataset summaries.
- **Data Visualisation:** Create charts to understand data patterns.
- **Data Quality Checker:** Identify missing values and potential data issues.
- **Automatic Insights:** Discover useful information from numerical columns.
- **AI Assistant:** Ask questions about datasets using a local LLM.
- **Downloadable Reports:** Export statistical analysis reports as CSV files.
- **Interactive Dashboard:** Navigate through different analysis features using a user-friendly interface.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive web application |
| Pandas | Data processing and analysis |
| Ollama | Local LLM integration |
| Llama 3.2 (1B) | Local AI language model |
| OpenPyXL | Excel file support |

## 📁 Project Structure

```text
DataSage/
│
├── app.py
├── test_ai.py
├── sample_sales.csv
├── requirements.txt
├── README.md
├── .gitignore
│
└── screenshots/
    ├── dashboard.png
    ├── analysis.png
    ├── visualisation.png
    └── ai-assistant.png
```

## 🚀 Installation and Setup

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

For Windows Command Prompt:

```cmd
.venv\Scripts\activate.bat
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Install Ollama and download the AI model

Install Ollama from its official website:

https://ollama.com/

Download the model:

```bash
ollama run llama3.2:1b
```

Keep Ollama available while using the application.

### 7. Run DataSage

Open another terminal in the project folder, activate the virtual environment, and run:

```bash
streamlit run app.py
```

The application will open in your browser.

## 📸 Application Screenshots

### Dashboard
![DataSage Dashboard](screenshots/dashboard.png)

### Data Analysis
![Data Analysis](screenshots/analysis.png)

### Data Visualisation
![Data Visualisation](screenshots/visualisation.png)

### AI Assistant
![AI Assistant](screenshots/ai-assistant.png)

## 🧠 How the AI Assistant Works

DataSage combines rule-based data analysis with local LLM integration.

- Common analytical questions are answered using Pandas calculations.
- Other questions are sent to the locally running Llama 3.2 model through Ollama.
- Dataset information and a statistical summary are provided as context to the AI model.

This approach helps provide accurate results for supported calculations while allowing natural-language interaction.

## 📂 Sample Dataset

The project includes `sample_sales.csv`, which can be used to test dataset uploads, statistical calculations, visualisations, and AI-assisted analysis.

## 🔮 Future Improvements

- More advanced AI-powered data analysis.
- Support for additional file formats.
- Improved automated insights.
- Enhanced data visualisation options.
- More flexible natural-language query handling.

## 👩‍💻 Author

**Bhavya Dosapati**

Developed as an AI/ML learning project.
