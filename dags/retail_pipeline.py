from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.python import PythonOperator
import pandas as pd

# Default settings for all tasks
default_args = {
    'owner': 'you',
    'depends_on_past': False,
    'start_date': datetime(2024, 9, 1),
    'retries': 1,
    'retry_delay': timedelta(minutes=5),
}

# Create the DAG
dag = DAG(
    'retail_analysis_pipeline',
    default_args=default_args,
    description='My first retail data pipeline',
    schedule='@daily',  # CHANGED: schedule_interval -> schedule
    catchup=False,
    tags=['retail', 'learning'],
)

def load_clean_data():
    df = pd.read_csv('online_retail.csv')
    print(f"Loaded {len(df)} rows")

    df_clean = df.dropna(subset=['CustomerID'])
    # df_clean = df_clean[['Quantity']>0]
    # df_clean = df_clean[['UnitPrice']>0]
    df_clean['TotalAmount'] = df_clean['Quantity'] * df_clean['UnitPrice']
    df_clean['InvoiceDate'] = pd.to_datetime(df_clean['InvoiceDate'])

    print(f"After cleaning: {len(df_clean)} rows")

    df_clean.to_csv('/tmp/clean_retail_data.csv', index=False)
    return f"Cleaned data saved: {len(df_clean)} rows"

def analyze_customers():
    """Analyze customer spending patterns"""
    print("Analyzing customers...")
    
    # Load clean data
    df = pd.read_csv('/tmp/clean_retail_data.csv')
    
    # Customer analysis
    customer_sales = df.groupby('CustomerID').agg({
        'TotalAmount': 'sum',
        'InvoiceNo': 'nunique',
        'Quantity': 'sum'
    }).round(2)
    
    print(f"Analyzed {len(customer_sales)} customers")
    print(f"Average customer spend: ${customer_sales['TotalAmount'].mean():.2f}")
    print(f"Top customer spend: ${customer_sales['TotalAmount'].max():.2f}")
    
    return "Customer analysis complete"

def analyze_products():
    """Analyze product performance"""
    print("Analyzing products...")
    
    # Load clean data
    df = pd.read_csv('/tmp/clean_retail_data.csv')
    
    # Product analysis
    product_sales = df.groupby(['StockCode', 'Description']).agg({
        'TotalAmount': 'sum',
        'Quantity': 'sum'
    }).round(2)
    
    product_sales = product_sales.sort_values('TotalAmount', ascending=False)
    top_product = product_sales.head(1)
    
    print(f"Analyzed {len(product_sales)} products")
    print(f"Top product: {top_product.index[0][1]} (${top_product['TotalAmount'].iloc[0]:,.2f})")
    
    return "Product analysis complete"

load_task = PythonOperator(
    task_id='load_clean_data',
    python_callable=load_clean_data,
    dag=dag,
)

customers_task = PythonOperator(
    task_id='analyze_customers',
    python_callable=analyze_customers,
    dag=dag,
)

products_task = PythonOperator(
    task_id = 'analyze_products',
    python_callable=analyze_products,
    dag=dag,
)

load_task >> [customers_task, products_task]