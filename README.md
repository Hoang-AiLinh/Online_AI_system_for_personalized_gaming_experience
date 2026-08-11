# Real-time Gaming Behavior Prediction System

A real-time data pipeline for predicting player engagement using **Apache Kafka, Spark Streaming, PostgreSQL, and Machine Learning**.

## Overview

The system processes gaming behavior data in real time and predicts player engagement levels using a **Random Forest classifier**.

```text
PostgreSQL → Debezium CDC → Kafka → Spark Streaming
→ ML Prediction → PostgreSQL → Flask Dashboard
```

## Tech Stack

* **Data Streaming:** Apache Kafka, Debezium
* **Big Data Processing:** Apache Spark, PySpark
* **Machine Learning:** PySpark MLlib, Random Forest
* **Database:** PostgreSQL
* **Backend & Dashboard:** Flask
* **Deployment:** Docker, Docker Compose
* **Language:** Python

## Key Features

* Real-time data ingestion with CDC
* Stream processing with Spark Structured Streaming
* Player engagement prediction
* PostgreSQL prediction storage
* Real-time Flask dashboard
* Dockerized data pipeline

## Project Structure

```text
├── data/
├── dashboard/
├── models/
├── checkpoints/
├── data_ingestion.py
├── pyspark-randomforest.ipynb
├── pyspark-streaming.ipynb
├── docker-compose.yml
├── requirements.txt
└── HUONG_DAN.md
```

## Machine Learning

**Model:** Random Forest Classifier
**Target:** Player engagement level
**Framework:** PySpark MLlib

Player demographics, session metrics, and gaming behavior are processed using `StringIndexer` and `VectorAssembler` before prediction.

## Dashboard

The Flask dashboard provides:

* Real-time prediction monitoring
* Player statistics
* Engagement distribution
* Interactive data exploration

## Authors

**Nguyễn Hoàng Ái Linh**

**Contributor:** Trần Long Vũ

---

For detailed setup instructions, see `HUONG_DAN.md`.
