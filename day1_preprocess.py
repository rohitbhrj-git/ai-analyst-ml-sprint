import pandas as pd

data = {
    'Name': ['Alice', 'Bob', 'Charlie', 'David' , 'Omar'],
    'Age': [25, None, 35, 40, None],
    'salary': [50000, 60000, 70000, None, None]
}

df = pd.DataFrame(data)
print("original Dataframe")
print(df)

print(df.isnull().sum())

print("\nDataframe after dropping rows with missing values")
df_dropped = df.dropna()
print(df_dropped)

df.fillna({'Age': df['Age'].mean(), 'salary': df['salary'].mean()}, inplace=True)
print("\nDataframe after filling missing values with mean")
print(df)