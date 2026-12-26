# Crop type mapping from Sentinel-2 imagery

Predicts the crop grown in each farm field, with probabilities, and estimates crop area.

## Data
AgriFieldNet competition dataset: single-date Sentinel-2 chips (256 x 256, 12 bands) with field IDs and crop labels.
Source: `https://radiantearth.blob.core.windows.net/mlhub/ref_agrifieldnet_competition_v1`
The data is not included here. See its README and documentation for licence and citation terms.

## Method
- Field-level means of 12 bands and 5 indices (NDVI, NDRE, NDWI, NDMI, NDBI), using inner pixels
- Development / held-out split by chip (about 80 / 20)
- Random Forest, HistGradientBoosting, Logistic Regression, CatBoost, XGBoost, LightGBM, Extra Trees and a small U-Net

## Held-out results (1,203 fields)
| Task | Model | Log loss | Accuracy | Macro-F1 |
|---|---|---|---|---|
| 13 classes | HGB + LogReg + calibrated RF | 0.893 | 68.9% | 0.219 |
| 7 classes | XGBoost | 0.859 | 69.3% | 0.418 |
| 7 classes | Extra Trees | 0.852 | 68.7% | 0.427 |
| 7 classes | Trees + U-Net | 0.828 | not reported | 0.407 |

7 classes: Wheat, Mustard, Fallow, Sugarcane, Maize, Rice, Other.

![Held-out map](figures/pmap_heldout.png)

## How to run (Google Colab)
Set `PROJECT` in the setup cell of each notebook to your Drive folder, then run in order:
1. `01_data_download_cleaning`
2. `02_features_and_split`
3. `03_band_experiments`
4. `04_models` (GPU)
5. `05_area_and_maps`

## Limitations
- Rare crops are predicted poorly.
- The held-out set was evaluated several times during development, so results may be optimistic.
- The code that produced the saved `seven_class` results (used by one cell in notebook 4) is not included.
