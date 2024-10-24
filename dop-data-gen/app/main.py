from fastapi import FastAPI
from influxdb import InfluxDBClient
from Model import GPSData
from fastapi.responses import JSONResponse


# allos queries from the api
app = FastAPI()

# path to get information 

# terminal command  uvicorn main:app --reload --port 8001 # reload allows for reload instead of relaunching

'''
This is the potential method to add data from the front end
@app.post("/write")
async def write_data(data: GPSData):
    
    
    # this is to construct the tags and the fields 
    
    
    influx_points = []
    with open(dop_file, mode='r') as f:
        grid = f.readlines()
    grid.pop(0)
    for row in grid:
        values = row.split()
            
        tags = {
            'Latitude': data.latitude,
            'Longitude': data.longitude
        }

        fields = {
            'GDOP': data.gdop(values[]),
            'PDOP': data.pdop,
            'HDOP': data.hdop,
            'VDOP': data.vdop,
            'TDOP': data.tdop,
            'NUM IN VIEW': data.num_in_view
        }

        influx_point = {
            "tags": tags,
            "fields": fields,
            "measurement": data.measurement
        }
        influx_points.append(influx_point)


'''

client = InfluxDBClient(host = "host", port = 80, username= 'username', password='password', database= 'database')

@app.get("/data")
async def get_data(measurement: str):
    query = f'SELECT * FROM "{measurement}" ORDER by time DESC LIMIT 10'
    results = client.query(query)
    points = list(results.get_points())
    return JSONResponse(content = points)
