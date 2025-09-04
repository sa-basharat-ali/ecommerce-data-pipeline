# E-commerce Data Pipeline

A comprehensive data pipeline for analyzing e-commerce retail data using Apache Airflow, pandas, and modern data engineering practices.

## 🚀 Overview

This project implements an end-to-end data pipeline that processes online retail transaction data, performs data cleaning, and generates customer and product analytics. The pipeline is orchestrated using Apache Airflow and includes data quality checks, transformations, and reporting.

## 📊 Dataset

The pipeline processes the [Online Retail Dataset](https://archive.ics.uci.edu/ml/datasets/online+retail) from UCI Machine Learning Repository, which contains:

- **541,909 transactions** from 2010-2011
- **4,372 unique customers** across 38 countries
- **4,070 unique products**
- Transaction details including quantity, unit price, invoice date, and customer information

## 🏗️ Architecture

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Data Source   │───▶│  Airflow DAG    │───▶│   Analytics     │
│  (CSV/Excel)    │    │  (Orchestration)│    │   & Reports     │
└─────────────────┘    └─────────────────┘    └─────────────────┘
                              │
                              ▼
                       ┌─────────────────┐
                       │  Data Cleaning  │
                       │  & Validation   │
                       └─────────────────┘
```

## 🛠️ Tech Stack

- **Apache Airflow** - Workflow orchestration
- **Python** - Data processing and analysis
- **Pandas** - Data manipulation and analysis
- **Docker** - Containerization
- **dbt** - Data transformation (planned)

## 📁 Project Structure

```
data-pipeline/
├── dags/                          # Airflow DAGs
│   ├── retail_pipeline.py         # Main retail analysis pipeline
│   └── exampledag.py              # Example DAG
├── include/                       # Shared utilities and configurations
├── plugins/                       # Custom Airflow plugins
├── tests/                         # Test files
│   └── dags/
│       └── test_dag_example.py    # DAG tests
├── data.ipynb                     # Jupyter notebook for data exploration
├── Dockerfile                     # Docker configuration
├── requirements.txt               # Python dependencies
└── README.md                      # This file
```

## 🚀 Getting Started

### Prerequisites

- Python 3.8+
- Docker (optional)
- Apache Airflow 2.0+

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/sa-basharat-ali/ecommerce-data-pipeline.git
   cd ecommerce-data-pipeline
   ```

2. **Create virtual environment**
   ```bash
   python -m venv pipeline_env
   source pipeline_env/bin/activate  # On Windows: pipeline_env\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up Airflow**
   ```bash
   export AIRFLOW_HOME=$(pwd)/airflow
   airflow db init
   airflow users create --username admin --firstname Admin --lastname User --role Admin --email admin@example.com
   ```

5. **Start Airflow**
   ```bash
   airflow webserver --port 8080
   airflow scheduler
   ```

### Using Docker

```bash
# Build the Docker image
docker build -t ecommerce-pipeline .

# Run with docker-compose (if available)
docker-compose up -d
```

## 📈 Pipeline Features

### Data Processing Tasks

1. **Data Loading & Cleaning**
   - Loads retail transaction data
   - Removes records with missing CustomerID
   - Calculates total amount per transaction
   - Converts date fields to proper datetime format

2. **Customer Analysis**
   - Total spending per customer
   - Number of orders per customer
   - Total items purchased
   - Customer segmentation insights

3. **Product Analysis**
   - Revenue per product
   - Quantity sold per product
   - Unique customers per product
   - Top-performing products identification

### Key Metrics

- **Customer Metrics**: Average spend ($1,898.46), median spend ($648.08)
- **Product Metrics**: Top product revenue ($132,870.40)
- **Sales Trends**: Peak month (November 2011) with $1.13M revenue
- **Data Quality**: 135,080 missing CustomerIDs (25% of records)

## 🔧 Configuration

### Airflow DAG Configuration

The main pipeline (`retail_pipeline.py`) includes:

- **Schedule**: Daily execution
- **Retry Logic**: 1 retry with 5-minute delay
- **Task Dependencies**: Parallel execution of customer and product analysis
- **Data Persistence**: Intermediate results saved to `/tmp/`

### Environment Variables

Create a `.env` file for configuration:

```env
AIRFLOW_HOME=/path/to/airflow
DATA_PATH=/path/to/data
LOG_LEVEL=INFO
```

## 🧪 Testing

Run the test suite:

```bash
# Run DAG tests
python -m pytest tests/

# Test specific DAG
python -m pytest tests/dags/test_dag_example.py
```

## 📊 Data Exploration

The `data.ipynb` notebook provides:

- Data quality assessment
- Exploratory data analysis
- Customer behavior insights
- Product performance metrics
- Sales trend analysis

## 🚀 Deployment

### Local Development

```bash
# Start Airflow components
airflow webserver --port 8080 &
airflow scheduler &
```

### Production Deployment

1. **Database Setup**: Configure PostgreSQL/MySQL for Airflow metadata
2. **Executor Configuration**: Use Celery or Kubernetes executor
3. **Monitoring**: Set up logging and alerting
4. **Security**: Configure authentication and authorization

## 📝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🤝 Support

For questions and support:

- Create an [issue](https://github.com/sa-basharat-ali/ecommerce-data-pipeline/issues)
- Contact: [Your Email]

## 🔮 Roadmap

- [ ] Add dbt integration for advanced transformations
- [ ] Implement data quality monitoring
- [ ] Add machine learning models for customer segmentation
- [ ] Create interactive dashboards
- [ ] Add real-time data processing capabilities
- [ ] Implement data lineage tracking

## 📚 Resources

- [Apache Airflow Documentation](https://airflow.apache.org/docs/)
- [Pandas Documentation](https://pandas.pydata.org/docs/)
- [Online Retail Dataset](https://archive.ics.uci.edu/ml/datasets/online+retail)
- [Data Engineering Best Practices](https://github.com/datarevenue-berlin/open-source-data-engineering)

---

**Happy Data Engineering! 🎉**