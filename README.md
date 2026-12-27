# Crop Type Mapping from Sentinel-2 Imagery 🌾

Predicts which of **13 crop classes** grows in each farm field from a single-date satellite image, gives a probability for every class, and estimates crop area.

## Quick start

```bash
pip install -r requirements.txt   # first time only
python main.py
```

`main.py` trains the final model on `data/train_fields.csv`, tests it on two sample datasets (`data/sample_1.csv` and `data/sample_2.csv`, taken from held-out fields), prints accuracy, log loss and crop area, and saves predictions in `outputs/`. No GPU or Google Drive is needed.


## Key results (1,203 held-out fields, 13 classes)

| Method | Accuracy | Log loss (lower is better) |
|---|---|---|
| No image features | 39.4% | 1.539 |
| Random Forest | 68.8% | 0.928 |
| **Final model (4-model average)** | **69.2%** | **0.891** |

**Final model:** the equal-weight average of HistGradientBoosting, Logistic Regression, a calibrated Random Forest and CatBoost.

## Pipeline

```
Sentinel-2 chips (12 bands) + field boundaries
  -> average each field's inner pixels (12 bands + NDVI, NDRE, NDWI, NDMI, NDBI)
  -> split by chip (development / held-out, about 80 / 20)
  -> 4 models -> average their probabilities
  -> crop per field, crop area in hectares, maps
```

## Models compared (cross-validation on development data)

| Model | Log loss |
|---|---|
| CatBoost | 1.078 |
| Random Forest (calibrated) | 1.092 |
| XGBoost | 1.098 |
| Extra Trees | 1.107 |
| LightGBM | 1.116 |
| HistGradientBoosting | 1.141 |
| Logistic Regression | 1.182 |
| **4-model average** | **1.076** |

A small U-Net was also tested. It reached 52.6% accuracy on the held-out fields and is not part of the final model.

## Crop area estimates (held-out fields, hectares)

Adding up each field's probabilities was much closer than counting only the top prediction for Wheat, Mustard and Sugarcane, and similar for Fallow and Maize.

| Crop | True | From probabilities | From top prediction |
|---|---|---|---|
| Wheat | 160.3 | 160.8 | 215.2 |
| Mustard | 97.4 | 86.6 | 72.4 |
| Fallow | 79.3 | 80.3 | 79.1 |
| Maize | 17.9 | 17.4 | 17.5 |
| Sugarcane | 8.5 | 8.3 | 1.2 |

## Extra experiment: 7 classes

The main work and the final model use 13 classes. We also tried 7 classes (Wheat, Mustard, Fallow, Sugarcane, Maize, Rice, Other) as an extra experiment. Accuracy stayed about the same (around 69%).

The full 7-class pipeline is in `06_seven_class` (GPU). Some extra 7-class cells are also at the end of notebooks `03_band_experiments` and `04_models`.

## Data

[AgriFieldNet competition dataset](https://github.com/radiantearth/model_ecaas_agrifieldnet_gold): single-date Sentinel-2 chips (256 x 256 pixels, 10 m, 12 bands) with field IDs and crop labels.
Download source: `https://radiantearth.blob.core.windows.net/mlhub/ref_agrifieldnet_competition_v1`
The data is not included here. See the dataset documentation for licence and citation terms.

Classes: Wheat, Mustard, Lentil, Fallow, Green pea, Sugarcane, Garlic, Maize, Gram, Coriander, Potato, Berseem, Rice.

## How to run (Google Colab)

Set `PROJECT` in the setup cell of each notebook to your Drive folder, then run in order:

| Notebook | What it does |
|---|---|
| `01_data_download_cleaning` | Downloads and cleans the data |
| `02_features_and_split` | Splits by chip and builds field features |
| `03_band_experiments` | Tests which bands matter |
| `04_models` (GPU) | Compares the models |
| `05_area_and_maps` | Trains the final model, estimates area, draws maps |
| `06_seven_class` (GPU) | Extra experiment with 7 classes |


## Limitations

- Accuracy differs by crop: Wheat 87.8%, Maize 86.4%, Fallow 78.2%, but Mustard 34.0% (often predicted as Wheat) and Sugarcane 3.7%.
- Crops with very few fields are rarely predicted correctly.
- The held-out set was evaluated several times during development, so results may be optimistic.
- Only one image date and one dataset region were used.
## Project files (Google Drive)
[Open the Drive folder](https://drive.google.com/drive/folders/1SmqVr9CpWixDFoA639WIpgWIA1Lmr3JE?usp=drive_link)
