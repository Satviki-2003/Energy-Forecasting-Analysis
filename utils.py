import pandas as pd
import holidays

def create_features(idx):
    # fixed categories, so a short forecast range still produces the same columns as training
    hours = pd.get_dummies(pd.Categorical(idx.hour, categories=range(24)), prefix='h').iloc[:, 1:]
    months = pd.get_dummies(pd.Categorical(idx.month, categories=range(1, 13)), prefix='m').iloc[:, 1:]
    hours.index = idx
    months.index = idx
    f = pd.concat([hours, months], axis=1)
    f['is_weekend'] = (idx.dayofweek >= 5).astype(int)
    us_holidays = holidays.US(years=idx.year.unique())
    f['is_holiday'] = pd.Series(idx.date, index=idx).isin(us_holidays).astype(int)
    return f.astype(float)
