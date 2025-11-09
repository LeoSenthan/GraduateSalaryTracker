import pandas as pd
import numpy as np

df = pd.read_csv('data/underlying_data.csv')

df = df[ (df['qualification_level' == 'First degree']) & (df['YAG'].isin([1,3,5])) & (df['earnings_median'] != 'c')].copy()
df['earnings_median'] = pd.to_numeric(df['earnings_median'], errors = 'coerce')

