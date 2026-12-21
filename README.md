# Empty Desks: Have Falling Births Reached America's Schools?

PP434 data science project, LSE. Live page: https://a-christofides.github.io/project.html

This project tests how far falling US births explain the drop in public school enrollment since 2020, and what that means for school closures. All data is public.

This repository also holds my portfolio and personal site. The PP434 project is project.html and the data and script files listed below. Everything else is part of the portfolio or the site.

## How the project is built
Each chart in project.html reads one CSV file from this repository. The Vega-Lite code for each chart sits next to the chart in the page, with a SOURCE comment above its data line. The headline numbers on each chart are calculated from the data, so updating means changing a CSV file and pushing it.

## Data files and sources
| File | Used by | Source | How it is made |
|---|---|---|---|
| births_wonder.csv | raw download | CDC WONDER natality, 2007 to 2025 | raw |
| births_state.csv | births chart, scatter | CDC WONDER | CHECK |
| nces_enrollment.xlsx | raw download | NCES Digest, CHECK: which table | raw |
| enrollment_state.csv, enrollment_national.csv | intermediate files | NCES Digest 2025, Table 203.20 | CHECK |
| state_enrollment_wide.csv | enrollment chart, map | NCES Digest 2025, Table 203.20 | CHECK |
| kindergarten_national.csv | enrollment chart | NCES Digest 2025, Table 203.10 | typed by hand, one row per fall |
| grade_levels_state.csv, grades_national.csv | grades chart | NCES Digest 2025, Table 203.10 | clean_grade_levels.py (CHECK) |
| school_types.csv | school types chart | NCES Digest, Private School Universe Survey 2023-24, NCES household surveys (2019, 2023) | typed by hand |
| closures_by_year.csv | closures chart | Common Core of Data, via the Urban Institute Education Data Portal API | closures.py |
| closures_by_state.csv, closures_by_state_year.csv, closures_by_year_urban.csv | intermediate files | same as above | closures.py (CHECK) |
| state_changes.csv | scatter | births_state.csv and state_enrollment_wide.csv | make_state_changes.py |

## Scripts
- closures.py: asks the Urban Institute Education Data Portal API for every school marked closed in the Common Core of Data school directory and counts each school once, in the first year it appears closed. CHECK: add the base URL.
- clean_grade_levels.py: CHECK: one line on what it does.
- make_state_changes.py: builds state_changes.csv for the scatter.
Python 3 with pandas and requests. Run, for example: python closures.py
The Urban Institute portal blocked Google Colab, so closures.py has to be run on your own computer.

## How to update when new data is published
1. Births: add the new year to births_state.csv.
2. Enrollment: add the new fall as a column in state_enrollment_wide.csv, a row in kindergarten_national.csv, and rows in grades_national.csv.
3. School types: change the numbers in school_types.csv.
4. Closures: run closures.py and replace closures_by_year.csv.
5. Scatter: run make_state_changes.py to rebuild state_changes.csv.
6. In project.html, add the new year to the lists of years in the enrollment chart and the map, and raise the slider maximums.
7. Commit and push to GitHub. The charts and their headline numbers update.

## Notebook
Regression notebook (reproduces the 28%, 17% and 47% figures): https://colab.research.google.com/drive/1dj2hEPavqS8d10aqmyBkmgt-c-RAt5Uu?usp=sharing

## Limits
Private school and homeschool numbers come from different surveys, and my closure count is higher than NCES's official count (the two are not reconciled). Immigration and school funding are not in the data.
