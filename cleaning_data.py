import pandas as pd
df = pd.read_excel("Amazon_Training_Ecommerce_Raw_Data.xlsx",
                   sheet_name="Orders_Raw")
# df.info()
# print(df.isnull().sum())
# print(df[df['city'].isnull()])
# print(df[df['city'] == ''])
# print(df[df['city'].isnull()])
# import numpy as np
# print(df.replace('', np.nan, inplace=True))

# print(df.duplicated().sum())
# print(df.drop_duplicates(inplace=True))
# df = df.drop_duplicates()
# print("Shape after dropping duplicates:", df.shape)
# print(df['order_id'].duplicated().sum())
# print(df['order_id'].duplicated())
# df.drop_duplicates(
#     subset='order_id',
#     keep='first',
#     inplace=True
# )
# print(df.drop_duplicates())
# print(df['order_id'].duplicated().sum())

# print(df['category'].unique())
# df["category"] = df["category"].str.title()
# print(df['category'].unique())

# df['payment_method'] = (
#     df['payment_method']
#     .str.strip()
#     .str.title()
# )
# print(df['payment_method'])
# print(df.dtypes)
# df['order_date'] = pd.to_datetime(df['order_date'])
# print(df['order_date'])
# df['payment_date'] = pd.to_datetime(df['payment_date'])
# print(df['payment_date'])
# df['promise_delivery_date'] = pd.to_datetime(df['promise_delivery_date'])
# print(df['promise_delivery_date'])
# df['actual_delivery_date'] = pd.to_datetime(df['actual_delivery_date'])
# print(df['actual_delivery_date'])

# df.to_excel(
#     "Amazon_Cleaned_Data.xlsx",
#     index=False
# )
# print("Cleaned data saved to Amazon_Cleaned_Data.xlsx")

# df.to_csv(
#     "Amazon_Cleaned_Data.csv",
#     index=False
# )
# print("Cleaned data saved to Amazon_Cleaned_Data.csv")

# customers = pd.read_excel(
#     "Amazon_Training_Ecommerce_Raw_Data.xlsx",
#     sheet_name="Customers"
# )

# city_map = customers.set_index('customer_id')['city']

# df['city'] = df['city'].fillna(
#     df['customer_id'].map(city_map)
# )
# print(df['city'].isnull().sum())

# print(df['city'].isnull().sum())
# df.to_csv(
#      "Amazon_Cleaned_Data_3.csv",
#     index=False)
# print("Cleaned data saved to Amazon_Cleaned_Data_3.csv")
# print(df['city'].isnull().sum())

# import pandas as pd
# df = pd.read_csv("Amazon_Cleaned_Data_3.csv")
# print(df.shape)

import pandas as pd

df = pd.read_csv("Amazon_Cleaned_Data_3.csv")
print(df.head())
print(df.shape)
