import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv")
print(df.shape)
print(df.head())
print(df.isnull().sum())
print(df.groupby('Sex')['Survived'].mean())
print(df.groupby('Pclass')['Survived'].mean())
sns.barplot(x='Sex', y='Survived', data=df)
plt.title('Females ekkuva survive ayyaru')
plt.savefig('chart.png')
plt.show()