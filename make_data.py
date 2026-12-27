# Run ONCE in Google Colab to create the data folder from your Drive files.
import os, shutil
import pandas as pd
DST = os.environ.get("PROJECT", "/content/drive/MyDrive/agrifieldnet_project")
if DST.startswith("/content/drive"):
    from google.colab import drive
    drive.mount("/content/drive")

f = pd.read_pickle(f"{DST}/fields_table.pkl")[["field", "chip", "label", "n_pix", "set"]].merge(
    pd.read_pickle(f"{DST}/field_features_extra.pkl"), on="field")
cols = ["field", "label", "n_pix"] + [f"i_{n}" for n in ["B01","B02","B03","B04","B05","B06","B07","B08",
        "B8A","B09","B11","B12","NDVI","NDRE","NDWI","NDMI","NDBI"]]
os.makedirs("data", exist_ok=True)
f[f["set"] == "dev"][cols].to_csv("data/train_fields.csv", index=False)
held = f[f["set"] == "heldout"]                       # fields never used for training
chips = sorted(held["chip"].unique())
for i in (0, 1):                                      # two samples from different chips
    part = held[held["chip"].isin(chips[i::2])]
    part[cols].to_csv(f"data/sample_{i+1}.csv", index=False)
    print(f"sample_{i+1}.csv: {len(part)} fields")
shutil.make_archive("data_folder", "zip", ".", "data")
print("Created data_folder.zip")
try:
    from google.colab import files
    files.download("data_folder.zip")
except ImportError:
    pass
