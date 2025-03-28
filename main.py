import os
from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from influxdb import InfluxDBClient
import subprocess, datetime
from dop_data_gen import retrieve_sem_almanac


# connections into influxdb
INFLUXDB_HOST = "localhost"
INFLUXDB_PORT = "8086"
INFLUXDB_USERNAME = "myuser"
INFLUXDB_PASSWORD = "mypass"
INFLUXDB_DATABASE = "mydopdb"

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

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
        result = client.query(query)     
        points = list(result.get_points())       
        return {"results": points}
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/data/dop")
async def get_dop_data(date: str = Query(..., description="Date in YYYY-MM-DDTHH:MM:SS format")):

    # Query
    query = f"SELECT * FROM dop WHERE time = '{date}'"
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
    
# Round time down to the nearest hour
def floor_hour(date_str: str) -> str:
    """
    Converts a given timestamp string to the nearest past hour.
    Format: "YYYY-MM-DDTHH:MM:SSZ"
    """
    datetime_format = "%Y-%m-%dT%H:%M:%SZ"
    dt = datetime.datetime.strptime(date_str, datetime_format)
    floored_dt = dt.replace(minute=0, second=0)
    return floored_dt.strftime(datetime_format)

# Run generate_dop_data.py and write_toinfluxdb.py for given time key
def run_dop_generation(time_key: str):
    """
    Automates the process of generating DOP data and writing it to InfluxDB.
    """

    try:
        print(f"Retrieving SEM Almanac for {time_key[:10]}...")
        retrieve_sem_almanac.retrieve_sem_almanac(time_key[:10])  # Ensure SEM Almanac exists
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error retrieving SEM Almanac: {str(e)}")


    sem_file_path = os.path.join(BASE_DIR, "dop_data_gen", "current_sem.txt")
    dop_output_path = os.path.join(BASE_DIR, "dop_data_gen", "dop_output.txt")

    os.environ["TIME_KEY"] = time_key
    os.environ["INFLUXDB_WRITE_HOST_V1"] = INFLUXDB_HOST
    os.environ["INFLUXDB_WRITE_DB"] = INFLUXDB_DATABASE
    os.environ["INFLUXDB_WRITE_USER"] = INFLUXDB_USERNAME
    os.environ["INFLUXDB_WRITE_PASS"] = INFLUXDB_PASSWORD
    os.environ["SEM_ALM_FILE"] = sem_file_path
    os.environ["DOP_OUTPUT_FILE"] = dop_output_path

    generate_script = os.path.join(BASE_DIR, "dop_data_gen", "generate_dop_data.py")
    write_to_influx_script = os.path.join(BASE_DIR, "dop_data_gen", "write_to_influxdb.py")

    try:
        print(f"Running {generate_script}...")
        subprocess.run(["python", generate_script], check=True)
        print(f"Running {write_to_influx_script}...")
        subprocess.run(["python", write_to_influx_script], check=True)
    
    except subprocess.CalledProcessError as e:
        raise Exception(f"Error running scripts... {str(e)}")

@app.get("/generate-dop")
async def generate_dop(date: str = Query(..., description="Date in YYYY-MM-DDTHH:MM:SS format")):
    """
    API endpoint to generate DOP data and store it in InfluxDB.
    """
    try:
        date = floor_hour(date)

        if timestamp_exists(date):
            print(f"DOP Data exists in InfluxDB for {date}. Skipping DOP generation. Fetching DOP for {date}.")
            return {"message": f"DOP data already exists in InfluxDB for {date}."}

        # Run DOP generation scripts if timestamp does not exist in database
        run_dop_generation(date)  
        print(f"DOP data successfully generated for {date}")
        return {"message": f"DOP data generated for {date} and stored in InfluxDB"}

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

def timestamp_exists(time_key: str) -> bool:
    """
    Helper function to check if timestamp/DOP Data already exists in InfluxDB.
    """

    query = f"SELECT * FROM dop WHERE time = '{time_key}' LIMIT 1"
    try:
        result = client.query(query)
        points = list(result.get_points())
        return len(points) > 0
    except Exception as e:
        print(f"Error checking if DOP data exists: {e}")
        return False