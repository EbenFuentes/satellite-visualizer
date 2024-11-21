from datetime import datetime
from flask import Flask, render_template, url_for, request, flash, redirect, Request
from influxdb import InfluxDBClient
import requests

import os
# Environment variables
# InfluxDB V1
host = os.getenv("INFLUXDB_QUERY_HOST_V1")
database = os.getenv("INFLUXDB_DATABASE")
username = os.getenv("INFLUXDB_QUERY_USER")
password = os.getenv("INFLUXDB_QUERY_PASS")

app = Flask(__name__)
app.config['SECRET_KEY'] = '31bf4b18e69bd2c4d8f0182c76ea01e1c48f84e2abc27308'

influxdb_v1_client = InfluxDBClient(
    host=host, 
    port=80,
    # Seconds
    timeout=60,
    verify_ssl=False,
    username=username,
    password=password
)

def validate_inputs(request: Request) -> bool:
    """
    Validates the user's inputs.
    Checks if the start and end dates have been selected.
    TODO Check if end date > start date
    Checks if a constellation has been selected.
    If the any of the above have not been assigned to, then the user
    will be notified that at least of these values are empty.


    Args: request (Request): Contains the HTML form sent via POST request

    Returns: 
        bool: Returns True if the inputs have all been validated. False otherwise.
    """
    start = request.form['start']
    stop = request.form['stop']
    constellation = request.form.get('constellation', None)
    inputs_validated = True
    if start == 'False':
        flash('Start is required!')
        inputs_validated = False
    if stop == 'False':
        flash('Stop is required!')
        inputs_validated = False
    if constellation is None:
        flash('Constellation is required!')
        inputs_validated = False
    if not inputs_validated:
        return False
    return True

def query_influxdb_v1(start:str, stop:str, constellation:str, database:str):
    start_time = datetime.now()
    query = f'SELECT PDOP FROM {database}.autogen.computed_metrics_dop_stats WHERE time >= \'{start}\' AND time <= \'{stop}\' GROUP BY \"Latitude\", \"Longitude\"'
    
    columns = ['', 'result', 'table', '_time', 'Latitude', 'Longitude', '_measurement', 'DOP']
    print(f'Querying InfluxDB V1...') 
    result = influxdb_v1_client.query(query)
    # Create a 2d list containing the DOP data, starting with the column names
    result_list = [columns]
    for index, (key, point) in enumerate(result.items()):
        latitude = key[1]['Latitude']
        longitude = key[1]['Longitude']
        values = list(point)
        # Check 
        if len(values) > 0 and latitude != '' and longitude != '':
            time = values[0]['time']
            # Remote the "T" and "Z" from time
            time = time.replace("T", " ")
            time = time.replace("Z", "+00:00")
            pdop = values[0]['PDOP']
            col_index = index - 1
            # Append the current DOP row
            result_list.append([col_index, "_result", col_index, time, latitude, longitude, constellation, pdop])
    # NEEED TO CHANGE THIS // IT SHOULD NOT BE THIS   
    with open("./static/script/output.csv", 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerows(result_list)
    end_time = datetime.now()
    print(f"Time Elapsed for InfluxDB V1 Query: {end_time - start_time}")

@app.route('/', methods=('GET', 'POST'))
def get_data(measurements):
    response =  requests.get()

def index():
    if request.method == 'POST':
        start = request.form['start']
        stop = request.form['stop']
        constellation = request.form.get('constellation', None)
        inputs_validated = validate_inputs(request=request)
        if not inputs_validated:
            return render_template('index.html')
        query_influxdb_v1(start=start, stop=stop, constellation=constellation, database=database)
        return redirect(url_for('index'))    
    return render_template('index.html')



@app.route('/')
def home():
    return render_template('index.html')



app.run(host='0.0.0.0', port=5020, debug= True)
