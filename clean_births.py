# Cleans the CDC WONDER births export (state by year) into births_state.csv
# Input:  births_wonder.csv  (CDC WONDER natality export, 2007 to 2025, one row per state per year)
# Output: births_state.csv   (columns: state, state_code, year, births)
import pandas as pd

# Read the raw export (keep state codes as text so 01 stays 01)
raw = pd.read_csv("births_wonder.csv", dtype={"State Code": str})

# The notes at the bottom of the export have no year, so dropping rows without a year removes them
raw = raw.dropna(subset=["Year"])

# Keep four columns and give them simple names
clean = raw[["State", "State Code", "Year", "Births"]].copy()
clean.columns = ["state", "state_code", "year", "births"]

# Make year and births whole numbers
clean["year"] = clean["year"].astype(int)
clean["births"] = clean["births"].astype(int)

clean.to_csv("births_state.csv", index=False)
print(clean.shape)