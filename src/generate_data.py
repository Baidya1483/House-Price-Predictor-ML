import pandas as pd
import numpy as np
import os

# Create the 'data' directory if it doesn't exist
if not os.path.exists('data'):
    os.makedirs('data')

# 1. Setup random seed for consistent results
np.random.seed(42)

# 2. Generate 500 fake houses
n_houses = 500

data = {
    'LotArea': np.random.randint(500, 5000, n_houses),
    'OverallQual': np.random.randint(1, 11, n_houses),
    'YearBuilt': np.random.randint(1950, 2024, n_houses),
    'GrLivArea': np.random.randint(800, 4000, n_houses),
    'FullBath': np.random.randint(1, 4, n_houses),
    'GarageCars': np.random.randint(0, 4, n_houses),
}

df = pd.DataFrame(data)

# This is the formula that was giving you errors in the terminal
df['SalePrice'] = (df['GrLivArea'] * 150) + (df['OverallQual'] * 25000) + \
                  (df['FullBath'] * 10000) + np.random.normal(0, 5000, n_houses)

# 3. Save it to your 'data' folder
df.to_csv('data/houses.csv', index=False)

print("✅ Success! 'houses.csv' has been created in your data folder.")