import pandas as pd

# Read the two cleaned files
births = pd.read_csv("births_state.csv")
enroll = pd.read_csv("enrollment_state.csv")

# One row per state, one column per year
b = births.pivot(index="state", columns="year", values="births")
e = enroll.pivot(index="state", columns="year", values="enrollment")

# Percent changes for the three windows used in the scatter chart
out = pd.DataFrame(index=b.index)
out["births_2014_2019"] = (b[2019] / b[2014] - 1) * 100
out["births_2009_2019"] = (b[2019] / b[2009] - 1) * 100
out["enroll_2019_2024"] = (e[2024] / e[2019] - 1) * 100
out["enroll_2020_2024"] = (e[2024] / e[2020] - 1) * 100
out["enroll_2014_2024"] = (e[2024] / e[2014] - 1) * 100

out = out.round(2).reset_index()
out.to_csv("state_changes.csv", index=False)
print(out.shape)
print(out.head(3).to_string())
