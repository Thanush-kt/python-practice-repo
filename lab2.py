import pandas as pd
import  matplotlib.pyplot as plt
import seaborn as sns

from sklearn.datasets import fetch_california_housing
housing_data=fetch_california_housing(as_frame=True)
data=housing_data.frame
print(data.head())
numerical_features = data.select_dtypes(include=['float64', 'int64']).columns

print(f"Numerical features:{list(numerical_features)}")

for features in numerical_features:
    plt.figure(figsize=(8,5))
    plt.hist(data[feature],bins=30,color='skyblue',edgecolor='black')
    plt.title(f"Histogram of {feature}")
    plt.xlabel(feature)
    plt.ylabel("Frequency")
    plt.grid(axis='y',linestyle='--',alpha=0.7)
    plt.title(f"box plot of {feature}")
    plt.xlabel(feature)
    plt.show()

    Q1=data[feature].quantile(0.25)
    Q3=data[feature].quantile(0.75)
    IQR=Q3-Q1
    lower_bound=Q1-1.5*IQR
    upper_bound=Q3+1.5*IQR
    outliers=data[(data[feature]<lower_bound)|(data[feature]>upper_bound)]
    print(f"outliers in {feature}:")
    print(outliers[feature].sort_values())