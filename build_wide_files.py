# Builds the two files the enrollment chart, map and grades chart read:
#   state_enrollment_wide.csv  (one row per state: students each fall 2014 to 2024, plus running closure totals)
#   grades_national.csv        (one row per year and grade, kindergarten to grade 12)
# Inputs: enrollment_state.csv, state_changes.csv, closures_by_state_year.csv, public_table_203_10.xlsx
# Needs:  pandas and openpyxl
import pandas as pd
import openpyxl

# 1. Students by state and year, one column per year
e = pd.read_csv("enrollment_state.csv")
e = e[e.year >= 2014]
w = e.pivot(index="state", columns="year", values="enrollment")
w.columns = [f"students_{c}" for c in w.columns]

# 2. The state code (fips) and region for each state, taken from state_changes.csv
meta = pd.read_csv("state_changes.csv")[["state", "fips", "region"]]

# 3. Closures: the running total of closed schools in each state, through each school year
c = pd.read_csv("closures_by_state_year.csv")
abbr = dict(AL="Alabama", AK="Alaska", AZ="Arizona", AR="Arkansas", CA="California", CO="Colorado", CT="Connecticut", DE="Delaware", DC="District of Columbia", FL="Florida", GA="Georgia", HI="Hawaii", ID="Idaho", IL="Illinois", IN="Indiana", IA="Iowa", KS="Kansas", KY="Kentucky", LA="Louisiana", ME="Maine", MD="Maryland", MA="Massachusetts", MI="Michigan", MN="Minnesota", MS="Mississippi", MO="Missouri", MT="Montana", NE="Nebraska", NV="Nevada", NH="New Hampshire", NJ="New Jersey", NM="New Mexico", NY="New York", NC="North Carolina", ND="North Dakota", OH="Ohio", OK="Oklahoma", OR="Oregon", PA="Pennsylvania", RI="Rhode Island", SC="South Carolina", SD="South Dakota", TN="Tennessee", TX="Texas", UT="Utah", VT="Vermont", VA="Virginia", WA="Washington", WV="West Virginia", WI="Wisconsin", WY="Wyoming")
c = c[c.state_location.isin(abbr)].copy()
c["state"] = c.state_location.map(abbr)
cy = c.pivot_table(index="state", columns="year", values="closed_schools", aggfunc="sum", fill_value=0).reindex(w.index).fillna(0)
cum = cy.cumsum(axis=1)
cum_df = pd.DataFrame({f"closed_cum_{y}": cum[y] for y in range(2013, 2024)})

# 4. Put it together and save
wide = meta.set_index("state").join(w).join(cum_df).reset_index()
order = ["fips", "state", "region"] + [f"students_{y}" for y in range(2014, 2025)] + [f"closed_cum_{y}" for y in range(2013, 2024)]
wide = wide[order].sort_values("fips")
for col in order[3:]:
    wide[col] = wide[col].astype(int)
wide.to_csv("state_enrollment_wide.csv", index=False)
print("state_enrollment_wide.csv:", wide.shape)

# 5. Students in each grade, kindergarten to grade 12, from NCES Digest Table 203.10
ws = openpyxl.load_workbook("public_table_203_10.xlsx", data_only=True).worksheets[0]
grade_columns = {7: "K", 8: "1", 9: "2", 10: "3", 11: "4", 12: "5", 13: "6", 14: "7", 15: "8", 18: "9", 19: "10", 20: "11", 21: "12"}
rows = []
for r in ws.iter_rows(values_only=True):
    year = str(r[0]).strip() if r[0] is not None else ""
    if year.isdigit() and 2014 <= int(year) <= 2024:
        for column, grade in grade_columns.items():
            rows.append({"year": int(year), "grade": grade, "students": int(str(r[column]).replace(",", "")) * 1000})
grades = pd.DataFrame(rows)
grades.to_csv("grades_national.csv", index=False)
print("grades_national.csv:", grades.shape) 