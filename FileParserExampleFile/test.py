import pandas as pd
import h5py
import numpy as np

# === Input files ===
csv_file = "C:/Users/hiwi_sla/Documents/project/FileParserExampleFile/input.csv"
hdf_file = "C:/Users/hiwi_sla/Documents/project/FileParserExampleFile/output.hdf"

# === Read CSV ===
df = pd.read_csv(csv_file)
print("✅ CSV columns:", df.columns.tolist())

# Normalize column names
df.columns = df.columns.str.strip().str.lower()

# Required columns
required_cols = ['nodeid', 'time', 'value1', 'value2']
for col in required_cols:
    if col not in df.columns:
        raise KeyError(f"Missing required column: {col}")

# === HDF hierarchy info ===
component = "MOUNTING"
situation = "TOPO"
result_item = "EFRATIO"
xydata_types = ["CHIS", "MHIS"]

# === Create HDF5 File ===
with h5py.File(hdf_file, "w") as f:
    f.create_dataset(".File Header", (2,), dtype="S80")[...] = [np.bytes_("PERMAS Export File"), np.bytes_("Version 1.0")]

    # Groups
    analysis_grp = f.create_group(f"{component}/{situation}")
    analysis_grp.create_dataset(".Analysis", data=np.bytes_("STATIC"))
    result_grp = analysis_grp.create_group(result_item)

    # .RowDes and .ColDes
    result_grp.create_dataset(".RowDes", data=df["nodeid"].astype(np.int64).values)
    col_des = result_grp.create_dataset(".ColDes", data=np.array([df["time"].iloc[0]], dtype=np.float64))
    col_des.attrs["Label"] = np.bytes_("Time")

    # Result Columns
    for i, col in enumerate(["value1", "value2"]):
        dset = result_grp.create_dataset(f"Column{i+1}", data=df[col].astype(np.float64).values)
        dset.attrs["Original Column ID"] = i + 1
        dset.attrs["Column type label"] = np.bytes_(col)

    # XY-DATA Groups
    for xytype in xydata_types:
        xy_grp = analysis_grp.create_group(f"XYDATA TYPE = {xytype}")
        absc = xy_grp.create_dataset(".Abscissae", data=df["time"].astype(np.float64).values)
        absc.attrs["Label"] = np.bytes_("Time")

        xy_grp.create_dataset(".Label", data=np.array(["Curve1_Label", "Curve2_Label"], dtype="S24"))
        curve1 = xy_grp.create_dataset("Curve1", data=df["value1"].astype(np.float64).values)
        curve1.attrs["Label"] = np.bytes_("Value1")

        curve2 = xy_grp.create_dataset("Curve2", data=df["value2"].astype(np.float64).values)
        curve2.attrs["Label"] = np.bytes_("Value2")

print(f"✅ Successfully wrote HDF file to: {hdf_file}")
