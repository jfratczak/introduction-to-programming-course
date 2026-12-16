# Lab 08 notes

## In class

- POMM arrow direction and the signs that support it
- How I checked the station location match
- CAND's missing comparison date and how the map shows it

## Homework

### D. Fault trace

- What could appear if I plotted all fault rows as one line
plt.plot() draws one continuous line connecting every row in order. Passing the full table at once connects the last vertex of one fault segment directly to the first vertex of the next segment, creating false straight lines cutting across empty areas of the map where no fault exists.
- Two stations near the fault, their signed offsets, and how their directions compare
LAND and MIDA
LAND,ok,-35.446000,33.787000,-120.473282,35.899790,-1.196350,-0.023406
MIDA,ok,22.872000,-45.379000,-120.458830,35.921913,0.105387,2.436606
Since MIDA has positive delta_east_mm value and negative delta_north_mm value its vector direction is bottom-right.
LAND has negative delta_east_mm and delta_north_mm positive its vector is pointing to the top-left.
Therefore, these two stations are moving in the opposite directions.
### E. Date arguments

- One error I got from a date test and what caused it
map_offsets.py: error: argument --before: invalid fromisoformat value: '2004-02-30'

Argparse passes the string '2004-02-30' into date.fromisoformat, which raises a ValueError because February 30 does not exist on the calendar, causing argparse to catch it and exit with a type-conversion error. 
### F. Compare the runs

| Run | Usable offsets | POMM East (mm) | POMM North (mm) | CAND status |
|---|---:|---:|---:|---|
| Standard | 13 | -37.706000 | 10.535000 | comparison unavailable |
| Later |  14 | -50.581000 | 10.535000 | ok |

- Change in POMM's signed offsets and what happened to the arrow length
In later the POMM's has longer arrow than in standard. Change in east directon: -12.875 mm, change in north direction: 0 mm
- Which CAND observations explain its status in each run
There ia a measurement on 2004-09-27 , but later the date jumps from 2004-09-28 directly to 2004-09-30, meaning 2004-09-29 is missing—so the standard run reports "comparison unavailable". In the later run, 2004-10-04 is present , giving both required dates and changing the status to "ok"
- Extra period of motion included in the later comparison
The later run includes the five extra days from September 29 to October 4, 2004, which captures ongoing post-earthquake ground motion (postseismic slip / afterslip) following the main September 28 rupture.