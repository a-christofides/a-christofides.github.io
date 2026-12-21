# Cleans NCES Digest Table 203.20 (public school enrollment by state) into enrollment_state.csv
# Input:  nces_enrollment.xlsx  (the table exactly as downloaded)
# Output: enrollment_state.csv  (columns: state, year, enrollment)
import pandas as pd

# Read the spreadsheet exactly as downloaded (header=None keeps every row)
raw = pd.read_excel("nces_enrollment.xlsx", header=None)

# The years in the table and the column each one sits in.
# Some columns are empty footnote columns, which is why the numbers skip.
# When NCES adds a new year, add it to both lists.
years = [1990, 2000, 2010, 2014, 2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024]
cols = [1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 13, 15, 17, 19]

# Alabama to Wyoming (50 states plus DC) sit in these rows
records = []
for i in range(11, 62):
    state = str(raw.iloc[i, 0]).replace("\xa0", " ").strip()
    for year, col in zip(years, cols):
        value = str(raw.iloc[i, col]).replace(",", "")
        records.append({"state": state, "year": year, "enrollment": int(value)})

clean = pd.DataFrame(records)
clean.to_csv("enrollment_state.csv", index=False)
print(clean.shape)