# Stock Market Data Pipeline

A Python data pipeline that cleans stock market data and displays it in an interactive Streamlit dashboard.

## What It Does

1. **Loads** CSV data from a URL
2. **Cleans** the data (fixes dates, removes duplicates, standardizes format)
3. **Creates** 3 aggregation files as Parquet:
   - Daily stats by ticker
   - Sector volume analysis
   - Daily return calculations
4. **Displays** interactive charts in a dashboard

## Setup

```bash
# Clone the repo
git clone https://github.com/yourusername/stock-market-analysis.git
cd stock-market-analysis

# Install UV
curl -LsSf https://astral.sh/uv/install.sh | sh

# Create environment and install dependencies
uv venv
source .venv/bin/activate  # Mac/Linux
uv pip install -r requirements.txt
```

## Run

```bash
# Run the full pipeline
python run_pipeline.py

# Start the dashboard
streamlit run 4_streamlit_app.py
```

Open `http://localhost:8501` in your browser.

## Files

- `1_load_raw_data.py` - Downloads and inspects CSV
- `2_clean_and_normalize.py` - Cleans data, saves as Parquet
- `3_create_aggregates.py` - Creates 3 aggregation files
- `4_streamlit_app.py` - Interactive dashboard
- `run_pipeline.py` - Runs all steps at once

## Requirements

- Python 3.10+
- pandas, numpy, streamlit, plotly, pyarrow

## Screenshots

![Dashboard](screenshots/dashboard.png)

## Author

Your Name - [GitHub](https://github.com/yourusername)

## License

MIT