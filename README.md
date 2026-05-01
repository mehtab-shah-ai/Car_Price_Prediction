# 🚗 Ford Car Price Prediction

## Results
| Metric      | Score   |
|-------------|---------|
| R2 Score    | 93.37%  |
| Adjusted R2 | 93.35%  |
| MAE         | £844.85 |
| RMSE        | £1208   |

## Tech Stack
Python, Scikit-learn, FastAPI, Streamlit

## How to Run
1. pip install -r requirements.txt
2. Run notebook to generate model
3. uvicorn app.app:app --reload
4. streamlit run app/streamlit_app.py

> Note: Model file not included (75MB)
> Run notebook to generate locally