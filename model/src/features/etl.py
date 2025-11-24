import pandas as pd

def process_data(df):
    df['trans_date'] = pd.to_datetime(df['trans_date_trans_time'])
    df['hour'] = df['trans_date'].dt.hour
    df['dayofweek'] = df['trans_date'].dt.dayofweek
    df['month'] = df['trans_date'].dt.month
    df['is_weekend'] = df['dayofweek'].isin([5, 6]).astype(int)
    df['distance'] = ((df['lat'] - df['merch_lat'])**2 + (df['long'] - df['merch_long'])**2).pow(0.5)
    df['dob'] = pd.to_datetime(df['dob'])
    df['age'] = (pd.Timestamp('now') - df['dob']).dt.days // 365

    delete_cols = ['trans_date_trans_time', 'trans_date', 'dob', 'lat', 'long', 'merch_lat',
                    'merch_long', 'cc_num', 'first', 'last', 'street', 'city', 'state', 'zip',
                      'trans_num']
    df = df.drop(columns=delete_cols)
    return df