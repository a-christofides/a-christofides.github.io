import re
import pandas as pd

# The two NCES tables you downloaded, and the name each grade level gets in the chart
files = {
    "nces_prek8.xlsx": "PreK to grade 8",
    "nces_grades9_12.xlsx": "Grades 9 to 12",
}

# The 50 states plus DC, taken from your cleaned enrollment file
states = set(pd.read_csv("enrollment_state.csv")["state"])

records = []
for file_name, level in files.items():
    raw = pd.read_excel(file_name, header=None)

    # Find the header row (the one that says "Fall 2014" and so on) and note which column each year is in.
    # The two tables have different layouts, which is why we look for the column instead of counting.
    year_columns = {}
    for row_number in range(0, 10):
        for column_number in range(raw.shape[1]):
            cell = str(raw.iloc[row_number, column_number])
            match = re.match(r"^Fall (\d{4})", cell)
            if match:
                year_columns[int(match.group(1))] = column_number
        if year_columns:
            break

    # Read each state row
    for row_number in range(raw.shape[0]):
        name = str(raw.iloc[row_number, 0]).replace("\xa0", " ").strip()
        if name in states:
            for year, column_number in year_columns.items():
                value = str(raw.iloc[row_number, column_number]).replace(",", "")
                if value.isdigit():
                    records.append({"state": name, "year": year, "level": level, "enrollment": int(value)})

clean = pd.DataFrame(records)
clean.to_csv("grade_levels_state.csv", index=False)
print(clean.shape)

# Check: the two grade levels should add up to the total enrollment file
total = pd.read_csv("enrollment_state.csv")
both = clean.groupby(["state", "year"])["enrollment"].sum().reset_index()
check = both.merge(total, on=["state", "year"], suffixes=("_levels", "_total"))
check["difference"] = check["enrollment_levels"] - check["enrollment_total"]
print("rows checked:", len(check), "| largest difference:", check["difference"].abs().max())
