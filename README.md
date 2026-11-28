# ⚡ PJMW Regional Grid: Predictive Load Forecasting Dashboard

<p align="left">
  <a href="https://time-series-forecasting-deployment-bsnecbsxuzxyhumrfxxrue.streamlit.app/" target="_blank">
    <img src="https://img.shields.io/badge/Streamlit-Live_Demo-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white&labelColor=FF4B4B" alt="Streamlit Live Demo">
  </a>
</p>

An interactive dashboard that generates hourly energy demand forecasts for the PJM Western Region grid, using a **LightGBM model** on calendar features (hour, month, weekend, US holidays), served through **Streamlit**.

## System Architecture 

<div align="center">
  <img src="assets/Forecast_pipeline.png" alt="PJMW Grid Forecasting System Pipeline" width="100%"/>
</div>

## Demo Video
![App Demo](/assets/Energy-Forecasting.gif)

## 💡 Business Context & Ecosystem Impact

### The Core Problem
Power grid operators face a continuous balancing act: 
* **Underestimating demand** forces grid operators into expensive, emergency spot-market energy purchases or risks local brownouts.
* **Overestimating demand** leads to fuel waste, unnecessary wear on generation assets, and severe financial inefficiencies.

### Intended Use
1. **Grid Dispatchers & Energy Traders:** Use the dynamic peak load metrics (e.g., tracking peak demand spikes) to purchase bulk power in advance on wholesale markets, avoiding expensive spot-market price spikes.
2. **System Reliability Engineers:** Inspect the hourly demand timeline and export downloadable CSV forecasts to plan infrastructure maintenance windows during low-demand baseline periods.

### Key Performance Indicators (KPIs)
* **Forecast Precision:** **8.08%** MAPE on a 365-day chronological holdout, versus **13.87%** for a naive baseline.
  
## 📊 App Features
- **Dynamic Horizon Simulation:** Move the sidebar slider to generate calendar-based forecasts from 1 to 30 days ahead, starting at the end of the dataset (Aug 2018).
- **Feature Pipeline:** On-the-fly engineering of time-based features, including weekends and structural calendar cycles, matching the training pipeline.
- **Dashboard:** Dark-themed operational interface complete with dynamic KPI metrics scaled to GWh, an interactive trend line profile, and an expandable raw data viewer.
- **Download the forecast as a CSV:** Built-in data export engine allowing grid operators to download forecasted profiles cleanly as a CSV.

## 🛠️ Tech Stack & Architecture
- **Frontend/Dashboard:** Streamlit
- **Time-Series Modeling:** LightGBM (scikit-learn API)
- **Data Processing & Feature Engineering:** Pandas, NumPy, Holidays
- **Model Serialization:** Pickle

## 📈 Model Results

Evaluated on a 365-day chronological holdout, forecast in one shot with no refitting.

| Model | MAE (MW) | RMSE (MW) | MAPE (%) |
|---|---|---|---|
| Naive | 785.39 | 999.68 | 13.87 |
| Seasonal naive | 792.11 | 1,045.92 | 13.45 |
| ARIMA(1,0,2) | 1,981.80 | 2,241.73 | 36.48 |
| SARIMA (90-day window) | 836.97 | 1,047.66 | 14.93 |
| SARIMAX (90-day window) | 799.14 | 1,017.74 | 14.09 |
| Linear regression | 545.10 | 712.36 | 9.29 |
| **LightGBM** | **479.94** | **644.88** | **8.08** |

SARIMA and SARIMAX used short windows because longer ones failed to converge or drifted, so that comparison is not like for like. The tree model cannot extrapolate long-term demand trends and does not react to recent demand.

## Project Structure
```text
├── .streamlit/ 
    └── config.toml                          # Basic Configuration of streamlit
├── Jupyter Notebook/
    ├── Forecasting_Energy_Demand_PJMW.ipynb      # Jupyter Notebook
├── assets/
    └── Forecast_pipeline.png                # System Architecture
├── dataset/ 
    └── PJMW_MW_Hourly.csv                   # Dataset for model training
├── model/                                   # Folder to store trained model 
├── app.py                                   # App logic
├── model_trainer.py                         # Model training code 
├── utils.py                                 # Frequently used functions
├── requirements.txt                         # Python dependencies
└── README.md                                # Project documentation
```

## 🚀 Local Setup Instructions

1. Clone this repository.
2. Install dependencies:

   pip install -r requirements.txt

3. Upload the [PJMW_Hourly Dataset](https://www.kaggle.com/datasets/robikscube/hourly-energy-consumption?select=PJMW_hourly.csv) to "dataset" folder

4. Run the model_trainer.py file to train the model:

   python model_trainer.py

5. Run the Streamlit application:

   streamlit run app.py
