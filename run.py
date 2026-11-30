import pandas as pd
from pixel_pipeline import run_pipeline_tiled, TrainingConfig

IMAGE = "m_4309627_sw_14_030_20250728.tif"
IMAGE_ID = "img_302d04704c"          # image_id used in the CSV

# 1. Labels (converted by convert_training_csv.py)
df = pd.read_csv("SiouxFalls_pipeline_input.csv")

# 2. Training choices (everything here is optional)
cfg = TrainingConfig(
    features=["R", "G", "B", "NIR", "NDVI"],   # or exclude_features=["grayscale"]
    max_per_class=20000,                       # stops WaterBody (199k rows) dominating
    preset="default",                          # "fast" | "default" | "accurate"
    rf_params={},                              # e.g. {"max_depth": 20}
    tune=False,                                # True = search hyperparameters (slower)
)

# 3. Train. The big image is cut into tiles first, then the model is trained.
result = run_pipeline_tiled(
    df,
    {IMAGE_ID: IMAGE},
    label_map={1: "Grass", 2: "Road", 3: "WaterBody"},
    source_crs="EPSG:26914",
    split="spatial_block",          # needed: only a few tiles, so whole-tile splits aren't possible
    block_size=64,
    tile_size=2048,
    tile_dir="tiles",
    config=cfg,
    output_dir="pipeline_output",
)

print(result.training.summary["features"])
print(result.metrics.get("test"))   # accuracy etc. on held-out blocks