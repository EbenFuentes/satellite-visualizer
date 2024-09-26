
# -*- coding: utf-8 -*-
"""
Author: Mark Mendiola, The Aerospace COrporation

This script is the main driver to compute station to GPS satellite visibility
analysis

The folling input is needed to perform the analysis
Input:
    year - year to perform the analysis
    month - month number to perform the analysis
    day - day of the month to perform the analysis
    tstep - time step at which to compute metrics [seconds]
    elev_mask - Elevation angle below which satellites are not
                considered visible [degrees]
    sem_file - SEM almanac containing the GPS satellites orbit states
    plot_dir - directory to store plots in
    svn2block - dictionary containing the SV number to satellite block
                mapping. Format is {SVNum: 'block'}
    stasLLH - dictionary holding latitude, longitude, altitude coordiantes
              for each station. Format is {'StaName': [lat,lon,alt]}

Output:
    Gantt charts, GDOP plots, and number of visible satellites plots for
    each station. The plots are stored as .png file at the user provided
    output directory plot_dir
"""

import utils as utils
import stationLocations as staLLH
import os
import numpy as np
from datetime import datetime, timedelta
import time
import multiprocessing as mp
import dop_grid as dop_grid

# get system time if user wants to check the program run time
start_run_time = time.time()

# Date at which to perform the analysis (year, month, day)
year = 2020
month = 9
day = 19

# time step at which to compute metrics: in seconds
# NOTE: recommend setting it to <= 60 seconds for more accurate results on
# when GPS satellites rise/set from the stations
tstep = 30

# Elevation angle below which satellites are not considered visible
elev_mask = 5.0  # degrees

# SEM almanac online source: https://www.navcen.uscg.gov/?pageName=gpsAlmanacs
# sem almanac file location
sem_file = 'current_sem_week53.txt'

# path to store plots in. makes a diretory if one doesn't already exist for
# the date the metrics are computed (month, day, year)
plot_dir = '../plots/%d-%d-%d_v4' % (month, day, year)
if not os.path.exists(plot_dir):
    os.makedirs(plot_dir)

# get the station locations dictionary
stasLLH = staLLH.staLLH

# Flag on whether to generate DOP for a user specified grid
# Note only generates the DOP grid for one time step
generateDOPGrid = True

# Grid for which to generate DOP values
longrid = np.linspace(-180, 180, 500 + 1)  # Latitude values in deg
latgrid = np.linspace(-90, 90, 250 + 1)  # Longitude Value in deg
propEpoch = [year, month, day, 0,0,0]


# GPS Constellation Status as of 4/15/2020
# Source: https://www.navcen.uscg.gov/?Do=constellationStatus
#Plane	Slot	SVN	PRN	Block-Type	Clock	Outage Date	Nanu-Type	Nanu-Subject
#A	1	65	24	IIF	CS
#A	2	52	31	IIR-M	RB
#A	3	64	30	IIF	RB
#A	4	48	7	IIR-M	RB
#A	6	74	4	III	RB	13 JAN 2020	USABINIT	2020004 - SVN74 (PRN04) USABLE JDAY 013/1734
#B	1	56	16	IIR	RB
#B	2	62	25	IIF	RB
#B	3	44	28	IIR	RB
#B	4	58	12	IIR-M	RB
#B	5	71	26	IIF	RB
#C	1	57	29	IIR-M	RB
#C	2	66	27	IIF	RB
#C	3	72	8	IIF	CS
#C	4	53	17	IIR-M	RB
#C	5	59	19	IIR	RB
#D	1	61	2	IIR	RB
#D	2	63	1	IIF	RB
#D	3	45	21	IIR	RB
#D	4	67	6	IIF	RB
#D	5	46	11	IIR	RB
#D	6	75	18	III	RB	01 APR 2020	USABINIT	2020015 - SVN75 (PRN18) USABLE JDAY 092/1945
#E	1	69	3	IIF	RB
#E	2	73	10	IIF	RB
#E	3	50	5	IIR-M	RB
#E	4	51	20	IIR	RB
#E	6	47	22	IIR	RB
#F	1	70	32	IIF	RB
#F	2	55	15	IIR-M	RB
#F	3	68	9	IIF	RB
#F	5	41	14	IIR	RB
#F	6	43	13	IIR	RB

# SV Number to Satellite Block mapping
# NOTE: check the NAVCEN website above for the latest update
svn2block = {65:	'IIF',
             52:	'IIR-M',
             64:	'IIF',
             48:	'IIR-M',
             74:	'III',
             56:	'IIR',
             62:	'IIF',
             44:	'IIR',
             58:	'IIR-M',
             71:	'IIF',
             57:	'IIR-M',
             66:	'IIF',
             72:	'IIF',
             53:	'IIR-M',
             59:	'IIR',
             61:	'IIR',
             63:	'IIF',
             45:	'IIR',
             67:	'IIF',
             46:	'IIR',
             75:	'III',
             69:	'IIF',
             73:	'IIF',
             50:	'IIR-M',
             51:	'IIR',
             47:	'IIR',
             70:	'IIF',
             55:	'IIR-M',
             68:	'IIF',
             41:	'IIR',
             43:	'IIR'
             }

# call the "main" function from the utils module to perform the analysis
utils.main(year, month, day, tstep, elev_mask, sem_file, plot_dir, svn2block,
           stasLLH)

# run time
print("--- %s seconds ---" % (time.time() - start_run_time))

# Generate DOP grid
if generateDOPGrid:
    # call python function to extract SEM almanac data
    wna, toa, alm, prn2svn = utils.sem_alm(sem_file)

    dop_grid_for_plot, dop_grid_for_stats = dop_grid.compute_dop_grid(alm, wna, toa, propEpoch, longrid, latgrid, elev_mask, "myoutfile.dat", writeFiles=True )

print("Complete.")