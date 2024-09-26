# -*- coding: utf-8 -*-
"""
Author: Mark Mendiola, The Aerospace COrporation

This script contains the coordinates for the monitor stations to be used in
the GPS visibility analysis.
The station designations along with the coordinates (latitue, longitude, height)
are stored in a dictionary that gets called by the main program to determine
the time periods that each GPS satellite is visible by each station at user
requested time epochs
"""
# Station LLH Coordinates: degrees, degrees, meters
staLLH = {
        'COSPM':  [38.80293749, 255.47540188, 1911.8072],
        'ASCNM':  [-7.95132797, 345.58786896,  106.3175],
        'DIEGOM': [-7.26983810,  72.37092954,  -64.3429],
        'KWAJM':  [ 8.72250554, 167.73051530,   39.6791],
        'HAWAIM': [21.56149666, 201.76065887,  425.8095],
        'CAPEM':  [28.48373856, 279.42769335,  -24.0787],
#        'AUSTM':  [-34.72897304, 138.64737131,   35.0136],
#        'ARGENM': [-34.91358891, 303.82369862,   40.8047],
#        'ENGLM':  [51.11761407, 359.09487700,  139.6928],
#        'BAHRM':  [26.20914491,  50.60814966,  -13.8053],
#        'ECUADM': [-0.13957911, 281.53272044, 2927.5288],
#        'USNOM':  [38.92056466, 282.93368194,   59.0325],
#        'ALASKM': [64.68788877, 212.88698282,  177.3105],
#        'NEWZM':  [-41.57618549, 173.74075488,  147.2520],
#        'SOUAFM': [-25.74649333,  28.22404535, 1413.8901],
#        'OSANM':  [37.08268907, 127.03358722,   64.5081],
        'WSMR':   [32.842314, -106.100425, 1247.5],
        'MRTAMA': [42.3646368,-71.09179, 12.0],
        'MSTACA': [37.4575372,-122.1786223, 22.0]
        }