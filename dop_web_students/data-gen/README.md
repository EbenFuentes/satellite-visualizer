# GPS Visibility Analysis

By Mark Mendiola, The Aerospace Corporation .

GPS visibility analysis from user provided monitor/ground stations. This program uses high fidelity GPS SEM almanac data. A rough estimate on the margin of error (conservative) for the generated Gantt charts, if we run it for 3 months into the future, is less than 100 km, which translates to about 5 minutes.

## Dependencies

Python 3.11 is recommended.

### Install

```sh
python -m pip install -r requirements.txt
```

## Run

Run the DOP data generation script to generate DOP data for the `propEpoch` variable (line 745 in `dop_grid.py`). It takes a few minutes to run.

```sh
python dop_grid.py
```

It outputs a data file called `myoutfile.dat` that contains the new DOP data.

## Next Steps

Store the data from `myoutfile.dat` into InfluxDB version 1.8. The website will query InfluxDB for this DOP data for this particular time step.
