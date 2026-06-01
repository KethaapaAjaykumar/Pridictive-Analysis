# CryptoPulse-ML 🪙📈

An elegant, high-performance Machine Learning workspace designed to predict Bitcoin price trends using advanced feature engineering, Exploratory Data Analysis (EDA), and gradient-boosted decision trees (XGBoost).

This repository serves as a complete sandbox for retrieving historical cryptocurrency data, analyzing price distributions, engineering technical indicators, and training predictive models for both regression and multi-class classification.

---

## 🌟 Key Features

*   **Automated Data Ingestion:** Modular script to fetch and compile historical Bitcoin price data from public market feeds with custom granularities (from 5-min intervals to weekly).
*   **Deep Feature Engineering:** Harnesses state-of-the-art technical analysis (TA) libraries to compute indicators including momentum, trend line shifts, and volatility.
*   **Predictive Analytics Pipeline:** Implements multi-class XGBoost models to classify price movements into discrete categories: **[UP, KEEP, DOWN]**.
*   **Clean Repository Workflow:** Contains built-in automation to strip execution metadata and output cells from Jupyter notebooks, ensuring lightning-fast Git syncs and clean commits.

---

## 📂 Project Structure

| File / Folder | Description |
| :--- | :--- |
| **`get_data.py`** | High-performance Python script to query historical market data and compile it to CSV format. |
| **`EDA.ipynb`** | Jupyter notebook for Exploratory Data Analysis, visualizing market trends and price relationships. |
| **`XGBoost.ipynb`** | Notebook containing model architecture, training loops, and validation metrics for XGBoost. |
| **`XGBoost_next_row.ipynb`**| Specialized model predicting consecutive row target targets. |
| **`settings.py`** | Global project configurations (dates, target percentages, periods, and markets). |
| **`utils.py`** | Custom evaluation metrics, train-test splitting mechanisms, and helper methods. |
| **`clean_notebooks.py`** | Utility script to clear outputs and size-optimize Jupyter notebooks before commits. |
| **`ideas.txt`** | A curation of prospective features, data sources, and modeling strategies. |
| **`requirements.txt`** | Modernized, version-flexible dependency file supporting modern Python environments. |

---

## 🚀 Getting Started

### 1. Prerequisites
Ensure you have **Python 3.8+** installed on your system.

### 2. Installation & Setup
Clone the repository and install the modernized dependencies:

```bash
# Clone the repository
git clone https://github.com/ajaykumarkethapa/CryptoPulse-ML.git
cd CryptoPulse-ML

# Create a virtual environment
python -m venv venv

# Activate the virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install the dependencies
pip install -r requirements.txt
```

### 3. Fetching Market Data
Configure your time frame and market symbols in `settings.py`, then download the dataset:
```bash
python get_data.py
```
This automatically compiles historical OHLCV data into a tidy structure inside the auto-created `data/` directory.

### 4. Running the Machine Learning Models
Open Jupyter Lab to explore the notebooks, engineer technical features, and train the XGBoost models:
```bash
jupyter lab
```

---

## 🧠 Modeling Framework
The trading task is modeled as a **Multi-Class Classification Problem**:
*   🟢 **UP:** Price increases above the specified upper threshold percentage (`PERCENT_UP`).
*   🟡 **KEEP:** Price remains within the threshold corridor.
*   🔴 **DOWN:** Price decreases below the specified lower threshold percentage (`PERCENT_DOWN`).

Models are evaluated using robust classification metrics in `utils.py`, including **Cohen's Kappa**, **Log Loss**, **Accuracy**, and custom **Confusion Matrices**.

---

## 🛠️ Repository Optimization (Git-Friendly)
To keep the repository lightweight and prevent personal environment paths from leaking in notebook warnings, run the cleaning utility before pushing updates:
```bash
python clean_notebooks.py
```
This utility strips out bulky binary plots and execution counters, reducing the notebook footprint by **99.9%** while keeping the underlying code and structure fully intact.

---

## 🔮 Future Roadmap
*   [ ] **Simulator Backtesting:** Build a continuous backtesting engine to simulate live trading returns.
*   [ ] **Macroeconomic Features:** Integrate global market indicators (S&P 500, Gold, EUR/USD exchange rates).
*   [ ] **Deep Learning Models:** Deploy LSTM recurrent neural networks and reinforcement learning agents (Q-learning).
*   [ ] **Real-Time Notification Systems:** Integrate automated alerts through Telegram, Email, or Slack webhooks.

---

## 📄 License
This project is licensed under the [MIT License](LICENSE) - see the file for details.
