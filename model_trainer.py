import pandas as pd
import lightgbm as lgb
from utils import create_features
import pickle

# Reading file
df=pd.read_excel('dataset/PJMW_MW_Hourly.xlsx',parse_dates=['Datetime'])

# sorting data according to timestamps to preserve chronology
df.sort_values(by='Datetime',inplace=True)

# set datetime as index
df.set_index('Datetime',inplace=True)

# dropping duplicate indexes
df=df[~df.index.duplicated()]

# checking for any missing timestamps
full_range = pd.date_range(start=df.index.min(), end=df.index.max(), freq='h')
df = df.reindex(full_range)
# Filling nulls
df.interpolate(method='linear',inplace=True)

df.index.freq='h'

# Define the cutoff point: exactly 365 days before the maximum date in the dataset
test_cutoff = df.index.max() - pd.Timedelta(days=365)

# Split the data chronologically
train = df[df.index <= test_cutoff].copy()
y_train = train['PJMW_MW']

# Build the advanced matrices
X_tr= create_features(y_train.index)

# Fit the model using both the raw target data and the training features
lgbm_model = lgb.LGBMRegressor(n_estimators=300, learning_rate=0.05, num_leaves=31, verbose=-1,random_state=42)
lgbm_model.fit(X_tr, y_train)

# Saving model
with open('model/model.pkl', 'wb') as file:
    pickle.dump(lgbm_model, file)
