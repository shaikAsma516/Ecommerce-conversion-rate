import pandas as pd
df = pd.read_csv('ecommerce_conversion.csv')
conversion_rate = (df['Purchased'].eq('Yes').mean())*100
print('Conversion Rate:', conversion_rate)
print(df.groupby('Traffic_Source')['Purchased'].apply(lambda x:(x=='Yes').mean()*100))
