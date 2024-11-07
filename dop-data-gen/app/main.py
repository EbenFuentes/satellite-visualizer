from fastapi import FastAPI, HTTPException
from influxdb import InfluxDBClient

# connections into influxdb
INFLUXDB_HOST = "localhost"
INFLUXDB_PORT = "8086"
INFLUXDB_USERNAME = "username"
INFLUXDB_PASSWORD = "password"
INFLUXDB_DATABASE = "mydopdb"


# allows queries from the api
app = FastAPI()

# path to get information 

# terminal command  uvicorn main:app --reload --port 8001 # reload allows for reload instead of relaunching


# instance of InfluxDBClient
# from modules
client = InfluxDBClient(
    host = INFLUXDB_HOST, 
    port = INFLUXDB_PORT, 
    username= INFLUXDB_USERNAME, 
    password= INFLUXDB_PASSWORD, 
    database= INFLUXDB_DATABASE
    )


# message to check fastapi is functioning
'''
@app.get("/")
async def read_root():
    return{"message": "Welcome to FastAPI with INFLUXDB"}
'''


@app.get("/data/dop")
async def get_dop():
    query = 'SELECT "Latitude", "Longitude", "GDOP" FROM "dop" LIMIT 10;'

    try:

        results = client.query(query)
        points = list(results.get_points())

        data = [ {
                "Latitude": point.get("Latitude"),
                "Longitude":point.get("Longitude"),
                "GDOP": point.get("GDOP")

            }
            for point in points
        ]
    
        return {"results":data}

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.route('/data')
def get_data():
    measurements = get_measurements_from_db()  # Call to retrieve the data
    return render_template('index.html', measurements=measurements)




'''
This is the potential method to add data from the front end side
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


'''
@app.get("/data/dop")
async def get_dop_data():

    # Query
    query = "SELECT * FROM dop LIMIT 10;"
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



'''
