import pandas as pd

# Read the two cleaned files
births = pd.read_csv("births_state.csv")
enroll = pd.read_csv("enrollment_state.csv")

# Census region for each state (North = Northeast + Midwest)
regions = {
    "Northeast": ["Connecticut", "Maine", "Massachusetts", "New Hampshire", "Rhode Island", "Vermont", "New Jersey", "New York", "Pennsylvania"],
    "Midwest": ["Illinois", "Indiana", "Michigan", "Ohio", "Wisconsin", "Iowa", "Kansas", "Minnesota", "Missouri", "Nebraska", "North Dakota", "South Dakota"],
    "South": ["Delaware", "District of Columbia", "Florida", "Georgia", "Maryland", "North Carolina", "South Carolina", "Virginia", "West Virginia", "Alabama", "Kentucky", "Mississippi", "Tennessee", "Arkansas", "Louisiana", "Oklahoma", "Texas"],
    "West": ["Arizona", "Colorado", "Idaho", "Montana", "Nevada", "New Mexico", "Utah", "Wyoming", "Alaska", "California", "Hawaii", "Oregon", "Washington"],
}
region_of = {}
for region, states in regions.items():
    for state in states:
        region_of[state] = region

births["region"] = births["state"].map(region_of)
enroll["region"] = enroll["state"].map(region_of)

# Total births and enrollment for each region and year (plus the whole United States)
b = births.groupby(["region", "year"])["births"].sum().unstack()
e = enroll.groupby(["region", "year"])["enrollment"].sum().unstack()
b.loc["United States"] = b.sum()
e.loc["United States"] = e.sum()

# Enrollment: percent change since 2014
first_year = 2014
last_year = int(e.columns.max())

rows = []
for region in e.index:
    for year in range(first_year, last_year + 1):
        change = (e.loc[region, year] / e.loc[region, first_year] - 1) * 100
        rows.append({"region": region, "year": year, "measure": "Public school enrollment", "change": round(change, 2)})

# Births: each birth year is moved forward five years, to the year those children start school
for region in b.index:
    for year in range(first_year, last_year + 1):
        birth_year = year - 5
        change = (b.loc[region, birth_year] / b.loc[region, first_year - 5] - 1) * 100
        rows.append({"region": region, "year": year, "measure": "Births five years earlier", "change": round(change, 2)})

out = pd.DataFrame(rows)
out.to_csv("region_changes.csv", index=False)
print(out.shape)
print(out[out.year == last_year].to_string(index=False))
