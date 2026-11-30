# tools-ml-software-eng
We are putting our progress in here. The other teams should use this as well.


To run the code, download all files and have a .tif image to train it on. The image will have to be named m_4309627_sw_14_030_20250728.tif, we are working to resolve this issue.

For the full image run 
  python run.py
  python predict_image.py pipeline_output\model.joblib m_4309627_sw_14_030_20250728.tif -o prediction_output --truth SiouxFalls_pipeline_input.csv --truth-image-id img_302d04704c --source-crs EPSG:26914

For the windowed image run
  python run_window.py
  python predict_image.py pipeline_output_window\model.joblib windows\img_302d04704c_c003104_r001323_6231x14260.tif -o prediction_window --truth SiouxFalls_pipeline_input.csv --truth-image-id img_302d04704c --source-crs EPSG:26914
