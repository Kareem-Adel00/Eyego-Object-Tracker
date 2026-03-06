# Real-Time Object Tracker - Eyego AI Technical Task

Interactive Python application for real-time object tracking using OpenCV.

## Implementation Details
- **Algorithm**: CSRT (Discriminative Correlation Filter with Channel and Spatial Reliability).
- **Why CSRT?**: Chosen for its robustness against scale changes and partial occlusions, outperforming KCF in dynamic environments.
- **Recovery**: Includes a manual re-selection feature (press 'r') to recover tracking after full occlusion.

## How to Run
1. `pip install -r requirements.txt`
2. `python tracker.py`
3. Select object and press **ENTER**.