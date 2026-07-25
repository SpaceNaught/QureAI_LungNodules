# QureAI Lung Nodule Identification Training Program

A PyQt5-based desktop application for radiology professionals to practice identifying difficult-to-find lung nodules on chest X-rays.

## Features

### 📝 Data Labeling Mode
- Select dataset folder containing XR_###.jpg and CT_###.png files
- View X-ray and CT scans side-by-side
- Draw circular ROI (Region of Interest) around lung nodules
- Rate difficulty from 1-5 stars
- Navigate through image pairs with Previous/Next
- Auto-saves annotations and ROI masks

### 🎮 Practice Game Mode
- Random selection of annotated nodules
- Click to identify nodule location on X-ray
- Instant feedback with overlay comparison
- See CT scan reference after submission
- Track score and accuracy
- Progress saved automatically

## Installation

### Prerequisites
- Python 3.7 or higher
- Windows OS (tested on Windows 10/11)

### Install Dependencies

```bash
cd "D:\Documents\QureAI_LungNodules"
pip install -r requirements.txt
```

This installs:
- PyQt5 (GUI framework)
- Pillow (Image processing)
- numpy (Numerical operations)

## Usage

### Launch the Application

```bash
python QureAI_LungNodules.py
```

Or from Visual Studio: Press F5

### Data Labeling Workflow

1. Click "📝 Data Labeling Mode"
2. Click "Select Dataset Folder"
3. Navigate to your dataset (e.g., `C:\Users\Charit\Desktop\Radiology Res\Research\QureAI_Nodules\QureAI_Images`)
4. For each image pair:
   - **Left panel**: X-ray with ROI drawing
   - **Right panel**: CT scan reference
5. Draw circular ROI:
   - Click center point on nodule
   - Drag to set radius
   - Release to finalize
   - Right-click to clear ROI
6. Set difficulty (1-5 stars)
7. Click "Next" to save and move to next image

**Keyboard Shortcuts**:
- Right-click: Clear ROI
- Window close: Auto-saves current annotation

### Practice Game Workflow

1. Click "🎮 Practice Game Mode"
2. View X-ray image (CT hidden initially)
3. Click where you think the nodule is located
4. Click "Submit Answer"
5. View results:
   - Green circle: Correct ROI
   - Red marker: Your guess
   - CT scan reference shown
   - Points awarded if click inside ROI
6. Click "Next Question" to continue
7. Complete all annotated cases

## Dataset Structure

### Input Format
Your dataset folder should contain:
```
dataset_folder/
├── XR_101.jpg   (Chest X-ray)
├── CT_101.png   (Corresponding CT scan)
├── XR_103.jpg
├── CT_103.png
└── ...
```

**Important**: Only `XR_###` and `CT_###` files are matched. Files with other prefixes (PXR, ACT, etc.) are ignored.

### Output Data
The application creates:

```
D:\Documents\QureAI_LungNodules\data\
├── annotations\
│   ├── dataset_index.json          # Master index of all pairs
│   └── annotations\
│       ├── XR_101.json             # Annotation metadata
│       ├── XR_103.json
│       └── ...
├── masks\
│   ├── nodulemask_101.png          # Binary ROI masks
│   ├── nodulemask_103.png
│   └── ...
└── progress\
    └── sessions\
        ├── session_20251210_153045.json  # Game session data
        └── ...
```

### Annotation JSON Format

```json
{
  "version": "1.0",
  "pair_id": "101",
  "xr_filename": "XR_101.jpg",
  "ct_filename": "CT_101.png",
  "roi": {
    "type": "circle",
    "center_x": 345.5,
    "center_y": 512.3,
    "radius": 42.8,
    "image_width": 1024,
    "image_height": 1024
  },
  "mask_filename": "nodulemask_101.png",
  "difficulty": 3,
  "created_at": "2025-12-10T12:30:00Z",
  "updated_at": "2025-12-10T12:30:00Z"
}
```

## Testing

### Test Core Functionality
```bash
python test_core.py
```

This verifies:
- Dataset scanning (should find 51 pairs in your dataset)
- ROI creation and point detection
- Annotation save/load

## Troubleshooting

### "No matching XR/CT pairs found"
- Ensure files follow naming pattern: `XR_###.jpg` and `CT_###.png`
- Check that both XR and CT exist for each pair
- File extensions must be .jpg (for XR) or .png (for both)

### "No annotated images found" (in Game Mode)
- Label at least one image in Data Labeling Mode first
- Game Mode requires existing annotations to work

### Images not displaying
- Verify image files are valid PNG/JPG format
- Check file permissions
- Review `qureai_nodules.log` for errors

### Application won't start
- Verify PyQt5 installation: `python -c "from PyQt5.QtWidgets import QApplication; print('OK')"`
- Check Python version: `python --version` (should be 3.7+)
- Review error messages in console

## Project Structure

```
QureAI_LungNodules/
├── QureAI_LungNodules.py      # Application entry point
├── requirements.txt            # Dependencies
├── test_core.py               # Core functionality tests
├── README.md                  # This file
├── IMPLEMENTATION_STATUS.md   # Development status
├── CLAUDE.md                  # Claude Code guidance
├── src/
│   ├── main_window.py        # Mode selection window
│   ├── labeling/             # Data labeling components
│   │   ├── labeling_window.py
│   │   ├── image_viewer.py   # Dual XR+CT viewer
│   │   ├── roi_drawer.py     # Circular ROI drawing
│   │   └── rating_widget.py  # Star rating
│   ├── game/                 # Game mode components
│   │   ├── game_window.py
│   │   ├── game_viewer.py    # Click capture
│   │   ├── result_display.py
│   │   └── score_tracker.py
│   ├── core/                 # Core services
│   │   ├── data_manager.py   # Data management
│   │   ├── image_loader.py   # Image loading & caching
│   │   ├── roi_manager.py    # ROI mask operations
│   │   └── progress_manager.py # Game progress
│   ├── models/               # Data models
│   │   ├── roi_data.py
│   │   ├── annotation.py
│   │   ├── image_pair.py
│   │   └── game_session.py
│   └── utils/                # Utilities
│       ├── geometry.py       # Point-in-circle detection
│       ├── file_utils.py     # File operations
│       └── validators.py     # Data validation
└── data/                     # Generated data (annotations, masks, progress)
```

## Technical Details

- **GUI Framework**: PyQt5
- **Image Processing**: Pillow (PIL)
- **Data Format**: JSON for metadata, PNG for masks
- **ROI Type**: Circular (center + radius)
- **Coordinates**: Stored in original image pixels
- **Caching**: LRU cache for loaded images (10 image limit)
- **Progress Saving**: Auto-save after each action

## Known Limitations

- Only supports circular ROIs (no irregular shapes)
- Single nodule per image
- No zoom/pan functionality (planned enhancement)
- No undo/redo in labeling mode
- Windows-only testing (should work on Linux/Mac with minor adjustments)

## License

Educational/Research use

## Support

For issues or questions, check `qureai_nodules.log` for detailed error messages.

## Version

1.0.0 - Initial Release (December 2025)
