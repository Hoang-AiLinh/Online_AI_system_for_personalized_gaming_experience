# Real-time Gaming Behavior Prediction System

A comprehensive big data streaming pipeline that predicts player engagement in real-time using Apache Spark, Kafka, and machine learning.

## 🎯 Overview

This project implements an end-to-end real-time data processing system that:
- Ingests gaming behavior data from PostgreSQL using Debezium CDC
- Streams data through Apache Kafka
- Processes data with Apache Spark Structured Streaming
- Predicts player engagement using Random Forest ML model
- Visualizes predictions through an interactive Flask dashboard

## 🏗️ Architecture

```
PostgreSQL (CDC) → Debezium → Kafka → Spark Streaming → ML Prediction → PostgreSQL → Dashboard
```

## 🚀 Features

- **Real-time Data Capture**: Change Data Capture (CDC) with Debezium
- **Stream Processing**: Apache Spark Structured Streaming
- **Machine Learning**: Random Forest classifier for engagement prediction
- **Interactive Dashboard**: Flask-based real-time visualization
- **Containerized**: Fully Dockerized services (Kafka, Zookeeper, PostgreSQL, Kafka Connect)
- **Scalable Architecture**: Distributed processing with PySpark

## 🛠️ Technology Stack

- **Big Data**: Apache Spark, Apache Kafka
- **Database**: PostgreSQL
- **ML Framework**: PySpark MLlib
- **Web Framework**: Flask
- **Containerization**: Docker, Docker Compose
- **CDC**: Debezium
- **Languages**: Python

## 📋 Prerequisites

- Python 3.8+
- Docker & Docker Compose
- VS Code (recommended)
- Thunder Client extension (for API testing)

## 📦 Project Structure

```
├── data/                           # Dataset
├── dashboard/                      # Flask dashboard
│   ├── app.py
│   ├── static/
│   └── templates/
├── models/                         # Trained ML models
├── checkpoints/                    # Spark streaming checkpoints
├── data_ingestion.py              # Initial data ingestion
├── data_ingestion_demo.py         # Demo streaming data
├── pyspark-randomforest.ipynb     # Model training notebook
├── pyspark-streaming.ipynb        # Real-time prediction notebook
├── docker-compose.yml             # Docker services configuration
├── requirements.txt               # Python dependencies
└── HUONG_DAN.md                  # Detailed setup guide (Vietnamese)
```

> **📖 Setup Guide**: For detailed installation and setup instructions, see [HUONG_DAN.md](HUONG_DAN.md)

## 📊 Data Pipeline

1. **Data Source**: Online gaming behavior dataset
2. **Training**: Historical player data for model training
3. **Streaming**: Real-time player input data
4. **Prediction**: Engagement level classification
5. **Storage**: Results stored in PostgreSQL
6. **Visualization**: Real-time dashboard updates

## 🤖 Machine Learning Model

- **Algorithm**: Random Forest Classifier
- **Features**: Player demographics, session metrics, gaming behavior
- **Target**: Player engagement level
- **Framework**: PySpark MLlib
- **Encoding**: StringIndexer for categorical features
- **Feature Assembly**: VectorAssembler

## 📈 Dashboard Features

- Real-time prediction monitoring
- Player statistics visualization
- Engagement level distribution
- Interactive data exploration

## 🔧 Services

| Service | Port | Description |
|---------|------|-------------|
| PostgreSQL | 5432 | Database |
| Kafka | 9092 | Message broker |
| Kafka Connect | 8083 | Debezium connector |
| Kafka UI | 18080 | Kafka monitoring |
| Dashboard | 5000 | Flask web UI |

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

This project is available for educational purposes.

## 👥 Authors

Nguyễn Hoàng Ái Linh

## 🤝 Contributors

Trần Long Vũ

## Acknowledgments

- Apache Spark community
- Debezium project
- Kafka ecosystem

---

**Note**: For detailed Vietnamese installation guide, see [HUONG_DAN.md](HUONG_DAN.md)
