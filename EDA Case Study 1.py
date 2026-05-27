#!/usr/bin/env python
# coding: utf-8

# In[ ]:


EDA -> Exploratory Data Analysis
_________________________________


# In[ ]:


1. understanding the data
2. preprocessing --> cleaning
  --> null values, duplicate values, renameing the columns, checking for any irrelevant values, outliers, 
     check the data type and correct it out, encoding, scaling
3. statistical analysis
4. create visualisation
  --> finding patterns, correlation, trends, max, min,
5. hypothesis testing
# -- make the data model ready


# In[ ]:


dataset link -- https://drive.google.com/file/d/1DAtwzzlpMGKg3ZCEVUwFliE4gHNjEbP_/view


# In[1]:


# importing the libraries
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


# In[2]:


df = pd.read_csv("BBData (1).csv")


# In[3]:


# print rows and columns

df.shape


# In[4]:


# print the names of the columns
df.columns


# In[5]:


df.head()


# In[6]:


# random 15 rows
# df.sample(15) # this gives output different for every run
# random_state = 0 (it is a parameter) is used to get the same random output everytime you run the code.
# here we can also use numbers like 1,42,100

df.sample(15, random_state = 0)


# In[8]:


df = df.drop(['index'], axis = 1)
# here we use axis = 0 for  rows operation and axis = 1 for columns operation.


# In[7]:


df.head()


# In[8]:


df.info()


# In[9]:


df.isnull().sum()


# In[ ]:


Handling the null values --> fill them fillna(0), fillna("unknown") or we can drop them dropna
_________________________________________________________________________________________________


# In[10]:


df = df.dropna(subset = ['product'])
# dropna is used to remove /delete the null(missing) values. NaN = MISSING VALUES
# subset helps us to focus on specific columns only. subset is used to specify which columns to check for null values.
# drops the row in which the product column was having a null value


# In[11]:


df.isnull().sum()


# In[ ]:


df['brand'] = df['brand'].fillna("Unknown")

# why this warning comes means " be carfeul while modifying dataframe"
# you may be changing a copy of dataframe, not the original dataframe.
# pandas gets confused whether: 
* df is original dataframe OR 
* a sliced/copied dataframe
so it gives a warning.
---> To avoid this warning  use .Loc this safely updates the original dataframe.


# In[13]:


df.loc[:, 'brand'] = df['brand'].fillna("Unknown")
# here :, means all rows
# loc is used to update the original dataframe.


# In[14]:


df.isnull().sum()


# In[15]:


df.loc[:, 'description'] = df['description'].fillna("Not Available")


# In[16]:


df.isnull().sum()


# In[17]:


df['rating'].value_counts() # shows unique vaalues + their counts


# In[22]:


df['rating'].unique() # it shows only unique values. duplicate values are removed.


# In[ ]:


# ratings is between the scale 1-5.

# any outliers -- no
# can therefore mean do the work -- yes


# In[19]:


grp1 = pd.DataFrame(df.groupby(['brand','category'])['rating'])
print(grp1)


# In[21]:


df['rating'] = df.groupby(['brand','category'])['rating'].transform(lambda x:x.fillna(x.mean()))
# groupby(['brand','category']) creates groups based on : brand, category
# ['rating'] selects only the rating column
# lambda x:x.fillna(x.mean()) for each group: calculate mean of ratings, replace missing values(NaN) with that mean.
# transform() returns output in the same row size as original dataframe.


# In[23]:


df.isnull().sum()


# In[24]:


df['rating'] = df.groupby('category')['rating'].transform(lambda x:x.fillna(x.mean()))


# In[25]:


df.isnull().sum()


# In[26]:


df['rating'] = df['rating'].fillna(df['rating'].mean())


# In[27]:


df.isnull().sum()


# In[28]:


df.duplicated().sum()


# In[30]:


# df = df.drop_duplicates()
df.drop_duplicates(inplace = True)
# here inplace = true means Make changes directly in the original dataframe df.
# so duplicated rows are permanently removed from df.


# In[31]:


df.duplicated().sum()


# In[ ]:


'''Find the unique columns in cat, sub-cat, brand -- try to run a loop to get the output the alltogether.'''


# In[4]:


col = ['category', "sub_category","brand"]

for column in col:
  print(f'\nColumn: {column}')
  print(f"Number of unique values:{df[column].nunique()}")
  print(f"Unique Values:")
  print(df[column].unique())


# In[ ]:


'''Most of the products are of which category?'''


# In[5]:


df['category'].value_counts()


# In[6]:


df['category'].value_counts().head(1)


# In[7]:


df['category'].value_counts().idxmax()


# In[ ]:


'''Which is the most available brand?'''


# In[8]:


df['brand'].value_counts().idxmax()


# In[ ]:


'''Statistical analysis'''


# In[9]:


df.describe() # gives statistical summary of all numerical columns


# In[11]:


df.describe(include ='O')  # gives statistical summary of your object data type columns


# In[12]:


df.describe(include = 'all') # to print both together num & categorical data


# In[14]:


df['discount'] = df['market_price'] - df['sale_price']


# In[15]:


df.info()


# In[16]:


df.head(10)


# In[ ]:


'''On an average how many products have been given on discount?'''


# In[17]:


len(df[df['discount']>0])


# In[18]:


len(df)


# In[19]:


len(df[df['discount']>0])/len(df) * 100


# In[20]:


((df['sale_price']<df['market_price']).mean() )*100


# In[21]:


df.to_csv("Updated_Product_data.csv")

