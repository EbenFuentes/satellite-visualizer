# CSULA DOP Web App

Capstone Project 2022-2023. This repo is the front end and visualization of the CSULA Capstone Project with The Aerospace Corporation. The process Dilution of Precision(DOP) data retrieved from InfluxDB and visualized in flask web application are containerized and executable with docker commands.

## Dependencies

* Python 3.12
* InfluxDB 1.8
* Flask v3

```sh
python -m pip install -r requirements.txt
```

### DOP Data

This web app requires DOP data to already exist in InfluxDB V1.8.

## Database - InfluxDB V1.8

Requires InfluxDB V1.8, with DOP data already in it.

## Configuration

Environment variables are used to setup the Flask web app.

> In VSCode, environment variables are read in from a `.env` file.

| env var name | description |
| --- | --- |
| `INFLUXDB_QUERY_HOST_V1` | The InfluxDB host for the V1 query client.  |
| `INFLUXDB_DATABASE` | The InfluxDB database to query for the V1 client. |
| `INFLUXDB_QUERY_USER` | The user credential for the V1 query client. |
| `INFLUXDB_QUERY_PASS` | The password credential for the V1 query client. |

## Run

Per the instructions in the Flask 3 website, you can run the application from the command line like so:

```sh

export INFLUXDB_QUERY_HOST_V1=localhost
export INFLUXDB_DATABASE=mydopdb
export INFLUXDB_QUERY_USER=myuser
export INFLUXDB_QUERY_PASS=mypass

export FLASK_APP=app.py
export FLASK_DEBUG=1

flask run --no-debugger --no-reload
```

## Development

VSCode is highly recommended for development. Create a new "Run and Debug" (button on the left sidebar) configuration for a Flask application using the VS Code UI. This will result in a `.vscode/launch.json` file being created in the project folder with the following contents:

```json
{
    "version": "0.2.0",
    "configurations": [
        {
            "name": "Python Debugger: Flask",
            "type": "debugpy",
            "request": "launch",
            "module": "flask",
            "env": {
                "FLASK_APP": "app.py",
                "FLASK_DEBUG": "1"
            },
            "args": [
                "run",
                "--no-debugger",
                "--no-reload"
            ],
            "jinja": true,
            "autoStartBrowser": false
        }
    ]
}
```

Then, you can run the application in Debug mode by pressing the "Run and Debug" button, then the "Play" button.
