from pathlib import Path
import joblib
from sklearn.datasets import fetch_california_housing
from sklearn.ensemble import RandomForestRegressor
data=fetch_california_housing()
model=RandomForestRegressor(n_estimators=100,random_state=42,n_jobs=-1)
model.fit(data.data,data.target)
Path('model').mkdir(exist_ok=True)
joblib.dump(model,'model/house_price_model.joblib')
print('Model trained')
