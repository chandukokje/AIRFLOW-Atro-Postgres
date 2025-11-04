## 🌦️ Weather Data Pipeline with Astro, Open-Meteo API, PostgreSQL & DBeaver
This project implements a real-time weather data pipeline using __Apache Airflow__ (via __Astro__) to fetch data from the Open-Meteo API, transform it using Python, and store it in a __PostgreSQL__ database running in Docker. You can explore the stored data using __DBeaver__.

## 🚀 Overview
- __Live weather ingestion__ from Open-Meteo API
- __Airflow DAG orchestration__ via Astro runtime
- __PostgreSQL__ for structured data storage
- __DBeaver__ for SQL data visualization and analysis
- __Dockerized deployment__ for full local reproducibility

## 🧱 Tech Stack
|Component|	Description|
|---------|------------|
| Airflow (Astro) | DAG scheduling, task orchestration |
| Open-Meteo API |	Source of real-time weather data |
| PostgreSQL |	Persistent storage for weather records |
| Docker |	Containerized deployment of all services |
| DBeaver |	GUI client for querying and visualizing data |
| Python |	Data fetching, transformation, and loading |

##
📁 Project Structure
```
C:\Learning\AirFlow\weather
├── vWeather                        # Python virtual environment
├── dags/
│   └── weather_etl.py              # Main DAG
├── docker-compose.yml              # Astro runtime image
├── requirements.txt                # Python dependencies
├── README.md
```
## 🔗 API Integration: Open-Meteo
Endpoint: https://api.open-meteo.com/v1/forecast

Parameters: latitude, longitude

Example:

```Python
import requests

url = "https://api.open-meteo.com/v1/forecast?latitude={LATITUDE}&longitude{LONGITUDE}&current_weather=true"

response = requests.get(url)
data = response.json()
```

## 🛢️ PostgreSQL Setup (Dockerized)
Add this to your docker-compose.yml:

```yaml
version: '3'
services:
  postgres:
    image: postgres:13
    container_name: postgres_db
    environment:
      POSTGRES_USER: postgres
      POSTGRES_PASSWORD: ******
      POSTGRES_DB: postgres
    ports:
      - "5432:5432"
    volumes:
      - postgres_data:/c/Learning/AirFlow/weather/postgres_data
  volumes:
    postgres_data:
```
## ⚙️ Astro Deployment
Initialize Astro project

`astro dev init`

Once development completed, run below command in terminal to create docker environment which provisions the docker containers for airflow and postgres database

`astro dev start`

You can use below command to restart the astro if any code changes are done.

`astro dev restart`

Access Airflow UI http://localhost:8080

## 🧪 DAG Highlights
- Runs on a schedule (e.g., every 3 hours)
- Fetches weather data for configured coordinates
- Transforms JSON into tabular format
- Inserts into PostgreSQL using PostgresHook

    ![alt text](image.png)

## 🖥️ Viewing Data in DBeaver
1. Install DBeaver: https://dbeaver.io/download/
2. Create a new PostgreSQL connection
    - Host: localhost
    - Port: 5432
    - Database: weather_data
    - User: postgres
    - Password: ******

3. Test Connection and start exploring your weather data tables.

## 🎯 Learning Objectives
- Build real-time data pipelines with Airflow
- Use Astro for containerized orchestration
- Integrate external APIs and relational databases
- Explore data visually with DBeaver
- Apply best practices for DAG modularity and retries