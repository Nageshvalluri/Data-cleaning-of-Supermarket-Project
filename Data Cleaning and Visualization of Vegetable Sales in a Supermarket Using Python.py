#!/usr/bin/env python
# coding: utf-8

# In[5]:


import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load Dataset
df = pd.read_csv(r"D:\annex1.csv")

# Data Cleaning
df.drop_duplicates(inplace=True)
df['Item Code'] = df['Item Code'].astype(str)
df['Category Name'] = df['Category Name'].str.replace('Â', '', regex=False)

# Basic Information
print(df.info())
print(df.describe(include='all'))

# Category Counts
category_counts = df['Category Name'].value_counts()
print(category_counts)

# Bar Chart
plt.figure(figsize=(10,5))
category_counts.plot(kind='bar', color='green')
plt.title('Products by Category')
plt.xlabel('Category')
plt.ylabel('Count')
plt.show()

# Pie Chart
plt.figure(figsize=(8,8))
category_counts.plot(kind='pie', autopct='%1.1f%%')
plt.ylabel('')
plt.title('Category Distribution')
plt.show()

# Count Plot
plt.figure(figsize=(10,6))
sns.countplot(y='Category Name',
              data=df,
              order=df['Category Name'].value_counts().index)
plt.title('Product Count by Category')
plt.show()


# In[ ]:





# In[ ]:




