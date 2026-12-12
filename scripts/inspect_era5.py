import xarray as xr
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

FILE_PATH = (
    PROJECT_ROOT
    / "data"
    / "external"
    / "era5_land"
    / "era5_land_2023_02.nc"
)

print("Opening ERA5-Land dataset...")

ds = xr.open_dataset(FILE_PATH)

print("\nDATASET INFORMATION")
print(ds)

print("\nAVAILABLE VARIABLES")

for variable in ds.data_vars:
    print(variable, ds[variable].attrs.get("units"))

print("\nCOORDINATES")
print(ds.coords)

print("\nVALIDATION COMPLETE!")

ds.close()