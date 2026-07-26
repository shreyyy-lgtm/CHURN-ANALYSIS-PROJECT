import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import sqlite3 

#import db 

conn=sqlite3.connect('customer_churn.db')

sql_query = '''
SELECT name
FROM sqlite_master
WHERE type='table';
'''
tables= pd.read_sql(sql_query,conn) #jitna bhi tables me data hai vo yaha store honge abhi 

#create table   and ab yaha pr usko data frame me convert karungi 

for table_name in tables ['name']:
    df=pd.read_sql(f'SELECT * FROM {table_name}',conn)
    globals()[f'df_{table_name}']=df
    # print(f'created dataframe:df_{table_name}')
    
conn.close()    

# #data cleaning
# # print(df_db_customer.head())
# # print(df_db_customer.tail())

# # #rename columns
# df=df_db_customer.rename(columns={ 'name':'coustmer_name'},inplace=True)
# # print(df_db_customer)

# # # #drop unecessary columns
df=df_db_customer.drop(columns=['interests', 'pincode'], inplace=True)
# # # # print(df_db_customer)


# # #dob data type change
df=df_db_customer['dob']=pd.to_datetime(df_db_customer['dob']) 
# # print(df_db_customer['dob'].head())


# #data standraziation
# print(df_db_customer['gender'].unique())

df=df_db_customer['gender']=df_db_customer['gender'].replace(to_replace='Women',value='Female')
df=df_db_customer['gender']=df_db_customer['gender'].replace(to_replace='Men',value='Male')
# print(df_db_customer['gender'].tail())

# # #removeing all the null values

State_county_mapping=df_db_customer.dropna(subset=['country']).set_index('state')['country'].to_dict()

df=df_db_customer['country']=df_db_customer['country'].fillna(df_db_customer['state'].map(State_county_mapping))
# # # print(df_db_customer['country'])


# # #NEXT DB

# print(df_db_subscription.info())
df=df_db_subscription['cancellation_date']= pd.to_datetime(df_db_subscription['cancellation_date'])
df=df_db_subscription['renewal_date']= pd.to_datetime(df_db_subscription['renewal_date'])
# # # print(df)

date_col=['subscription_start_date','renewal_date','cancellation_date']

df=df_db_subscription[date_col]=df_db_subscription[date_col].apply(pd.to_datetime)
# # # print(df_db_subscription[date_col].info())


# # # #NEXT DB
# # # print(df_db_support.info())
# # # print(df_db_support.head())

df=df_db_support['complaint_date']=pd.to_datetime(df_db_support['complaint_date'])
# # print(df_db_support['complaint_date'])

# df=df_db_support.drop(columns=['col_1','comment'],inplace=True)
# # # print(df_db_support)
# # # print(df_db_support.info())

# # #FEATURE ENNGINEERING AND DATA ANALYASIS

# # df=(df_db_subscription.merge(df_db_customer, on = 'customerid', how = 'left')
# #                     .merge(df_db_support, on= 'customerid', how = 'left'))
# # print(df.shape)

print(df_db_support['customerid'].value_counts())
df_db_support = df_db_support.drop_duplicates(subset='customerid', keep='first')
df = (df_db_subscription
        .merge(df_db_customer, on='customerid', how='left')
        .merge(df_db_support, on='customerid', how='left'))

print(df.shape)



#DATA ANALYISIS
df=pd.read_csv('final_vala_pakka.csv')

df.columns()


