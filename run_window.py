import pandas as pd
from pixel_pipeline import run_pipeline_windowed, TrainingConfig

IMAGE = "m_4309627_sw_14_030_20250728.tif"
IMAGE_ID = "img_302d04704c"

df = pd.read_csv("SiouxFalls_pipeline_input.csv")

cfg = TrainingConfig(features=["R", "G", "B", "NIR", "NDVI"], max_per_class=20000)

result = run_pipeline_windowed(
    df,
    {IMAGE_ID: IMAGE},

    # --- choose ONE way to pick the window ---
    around_points=True, pad=200,                 # box around all your labelled points, plus margin
    # window=(col_off, row_off, width, height),  # in pixels of the original image
    # bounds=(minx, miny, maxx, maxy), bounds_crs="EPSG:26914",   # in map coordinates
    # center=(x, y), size=2000, center_crs="EPSG:26914",          # centre point + size in pixels

    window_dir="windows",
    label_map={1: "Grass", 2: "Road", 3: "WaterBody"},
    source_crs="EPSG:26914",
    split="spatial_block",
    block_size=64,
    config=cfg,
    output_dir="pipeline_output_window",
)

print(result.window_index)            # where the crop sits in the original image
print(result.metrics.get("test"))
print(result.window_index["path"].iloc[0])