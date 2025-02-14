from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from influxdb import InfluxDBClient

# connections into influxdb
INFLUXDB_HOST = "localhost"
INFLUXDB_PORT = "8086"
INFLUXDB_USERNAME = "myuser"
INFLUXDB_PASSWORD = "mypass"
INFLUXDB_DATABASE = "mydopdb"

app = FastAPI()

# Configure CORS
origins = [
    "http://localhost:8080",  # Vue.js default port
    "http://localhost:5174",  # Vite default port (if using Vite)
    "http://127.0.0.1:8080",
    "http://127.0.0.1:5174",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Use ["*"] to allow all origins (not recommended for production)
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Instance of InfluxDBClient
client = InfluxDBClient(
    host=INFLUXDB_HOST,
    port=INFLUXDB_PORT,
    username=INFLUXDB_USERNAME,
    password=INFLUXDB_PASSWORD,
    database=INFLUXDB_DATABASE
)

@app.get("/")
async def read_root():
    return {"message": "Welcome to FastAPI with INFLUXDB"}

@app.get("/data")
async def get_data():
    try:
        query = 'SELECT Latitude, Longitude, GDOP, PDOP, HDOP, VDOP, TDOP, NumInView FROM dop LIMIT 500;'
        
# "time": "2024-08-21T15:40:30Z",
#             "GDOP": 1.53,
#             "HDOP": 0.64,
#             "Latitude": "90.0",
#             "Longitude": "96.48",
#             "NUM IN VIEW": 13.0,
#             "PDOP": 1.42,
#             "TDOP": 0.59,
#             "VDOP": 1.26

        result = client.query(query)
        
        points = list(result.get_points())
        
        return {"results": points}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/data/dop")
async def get_dop_data():

    # Query
    query = "SELECT * FROM dop;"
    #
    try: 
    # this is the part that sends the query to the db 
        result = client.query(query)
    # gets the points  (the data)
        points = list(result.get_points())
    # uses a dictionary to get data points [key, value]
        data = [{k: v for k, v in point.items()} for point in points]

        return {"results": data}
    
    # to catch exceptions within try                
    except Exception as e:
        raise HTTPException(status_code = 500, detail=str(e))