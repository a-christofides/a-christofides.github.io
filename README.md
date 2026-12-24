# Empty Desks: Have Falling Births Reached America's Schools?

PP434 Data Visualization for Public Policy project, LSE. Live page: https://a-christofides.github.io/project.html

This project tests the extent to which falling US births can explain the drop in public school enrollment since 2020, analyzing national birth trends, state trends, and associated private and homeschooling data. Note, all data is open sourced and public.

To ensure replicability as well as easy updating capabilities, this repository contains all data and script files listed below. Everything else is part of the portfolio or the site.

## How the project is built

Each chart in project.html reads one CSV file from this repository. The Vega-Lite code for each chart sits next to the chart in the page, with a SOURCE comment above its data line. The headline numbers on each chart are calculated from the data, so updating means changing a CSV file and pushing or uploading it directly to GitHub.

*Claude is a helpful tool in reading, merging and cleaning data if the scripts are unclear, or require further explanation. Claude was also used to help compile this README file to ensure best practices for replicability*

## Data files and sources

| File | Used by | Source | How it is made |
|---|---|---|---|
| births_wonder.csv | raw download | CDC WONDER natality, state by year, 2007 to 2025 | download |
| births_state.csv | births chart, scatter | CDC WONDER | clean_births.py |
| nces_enrollment.xlsx | raw download | NCES Digest 2025, Table 203.20 | download |
| enrollment_state.csv | feeds three files below | NCES Digest 2025, Table 203.20 | clean_enrollment.py |
| state_changes.csv | scatter | births_state.csv and enrollment_state.csv | make_state_changes.py |
| state_enrollment_wide.csv | enrollment chart, map | enrollment_state.csv, state_changes.csv (state codes and regions), closures_by_state_year.csv | build_wide_files.py |
| grades_national.csv | grades chart | NCES Digest 2025, Table 203.10 (https://nces.ed.gov/programs/digest/d25/tables/dt25_203.10.asp), saved as tabn203.10.xlsx | build_wide_files.py |
| kindergarten_national.csv | enrollment chart | NCES Digest 2025, Table 203.10 | typed by hand, one row per fall |
| school_types.csv | school types chart | NCES Digest, Private School Universe Survey 2023-24, NCES household surveys (2019, 2023) | typed by hand |
| closures_by_year_urban.csv, closures_by_state_year.csv | feed the files above and below | Common Core of Data, via the Urban Institute Education Data Portal API | closures.py |
| closures_by_year.csv | closures chart | red line: yearly totals of closures_by_state_year.csv for the 50 states and DC; grey line: NCES Digest Table 216.95 | totals added by hand |

## Scripts

Python 3 with pandas, requests and openpyxl. Run each from the folder that holds the files, for example: python closures.py

- clean_births.py: births_wonder.csv to births_state.csv.
- clean_enrollment.py: nces_enrollment.xlsx to enrollment_state.csv. When NCES adds a year, add it to the two lists at the top (the columns can shift between editions, so check them).
- make_state_changes.py: builds state_changes.csv (the percentage changes the scatter uses) from births_state.csv and enrollment_state.csv.
- build_wide_files.py: builds state_enrollment_wide.csv and grades_national.csv. It needs the Table 203.10 download saved as tabn203.10.xlsx.
- closures.py: asks the Urban Institute Education Data Portal API for every school marked closed in the Common Core of Data school directory, one year at a time, and counts each school once, in the first year it appears as closed. Base URL: https://educationdata.urban.org/api/v1/schools/ccd/directory/{year}/ with the filter ?school_status=2 (2 means closed). Years run from 2009 (only used to spot schools already closed) to 2023. The portal blocked Google Colab, so run it on your own computer.
- clean_grade_levels.py and the files it makes belong to an earlier chart and are not used by the page.

## How to update when new data is published

1. *Births:* save the new CDC WONDER export as births_wonder.csv and run clean_births.py.
2. *Enrollment:* save the new NCES Table 203.20 download as nces_enrollment.xlsx, add the new year to the two lists in clean_enrollment.py, and run it. Then run make_state_changes.py.
3. *Closures:* run closures.py, then add the new school year's total (50 states and ensure you include the nations capitol, DC, summed from closures_by_state_year.csv) to closures_by_year.csv.
4. *Map and grades:* save the new Table 203.10 download as tabn203.10.xlsx and run build_wide_files.py.
5. *Kindergarten:* add one row to kindergarten_national.csv.
6. *School types:* change the numbers in school_types.csv.
7. In project.html, add the new year to the lists of years in the enrollment chart and the map, and raise the slider maximums.
8. Commit and push to GitHub. The charts and their headline numbers update.

## Notebook

Regression notebook (reproduces the 28%, 17% and 47% figures): https://colab.research.google.com/drive/1dj2hEPavqS8d10aqmyBkmgt-c-RAt5Uu?usp=sharing

## Limits

Private school and homeschool numbers come from different surveys, and my closure count is higher than NCES's official count (the two are not reconciled). Immigration and school funding are not in the data. Further, to access the Urban Institute API and scrape, one must do so on VS Code, as the site restricts colab.
