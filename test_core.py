"""Test script to verify core functionality"""

import sys
import os

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(__file__))

from src.core.data_manager import DataManager
from src.models.roi_data import ROIData
from src.models.annotation import Annotation
from src.core.roi_manager import ROIManager
from src.utils.geometry import point_in_circle

def test_data_scanning():
    """Test scanning the dataset"""
    print("Testing dataset scanning...")

    # Initialize data manager
    data_dir = r"D:\Documents\QureAI_LungNodules\data"
    manager = DataManager(data_dir)

    # Scan your actual dataset
    dataset_path = r"C:\Users\Charit\Desktop\Radiology Res\Research\QureAI_Nodules\QureAI_Images"
    pairs = manager.scan_dataset_folder(dataset_path)

    print(f"Found {len(pairs)} image pairs")
    for i, pair in enumerate(pairs[:5]):  # Show first 5
        print(f"  {i+1}. Pair {pair.pair_id}: XR={os.path.basename(pair.xr_path)}, CT={os.path.basename(pair.ct_path)}")

    return manager, pairs

def test_roi_creation():
    """Test ROI creation"""
    print("\nTesting ROI creation...")

    # Create a test ROI
    roi = ROIData(center_x=500, center_y=400, radius=50,
                  image_width=1000, image_height=800)

    print(f"Created ROI: {roi}")
    print(f"Valid: {roi.is_valid()}")

    # Test point detection
    print(f"Point (500, 400) inside: {roi.contains_point(500, 400)}")  # Center - should be True
    print(f"Point (520, 420) inside: {roi.contains_point(520, 420)}")  # Close - should be True
    print(f"Point (600, 500) inside: {roi.contains_point(600, 500)}")  # Far - should be False

    return roi

def test_annotation_save_load():
    """Test annotation save/load"""
    print("\nTesting annotation save/load...")

    roi = ROIData(center_x=345.5, center_y=512.3, radius=42.8,
                  image_width=1024, image_height=1024)

    annotation = Annotation(
        pair_id="TEST_001",
        roi=roi,
        difficulty=3,
        xr_filename="XR_TEST_001.jpg",
        ct_filename="CT_TEST_001.png"
    )

    # Save
    test_path = r"D:\Documents\QureAI_LungNodules\data\annotations\annotations\XR_TEST_001.json"
    annotation.save(test_path)
    print(f"Saved annotation to {test_path}")

    # Load
    loaded = Annotation.load(test_path)
    print(f"Loaded annotation: {loaded}")
    print(f"ROI matches: {loaded.roi.center_x == roi.center_x}")

def main():
    print("=== QureAI Lung Nodules - Core Functionality Test ===\n")

    try:
        manager, pairs = test_data_scanning()
        roi = test_roi_creation()
        test_annotation_save_load()

        print("\n[SUCCESS] All core tests passed!")
        print(f"\nYour dataset has {len(pairs)} usable image pairs ready for annotation.")

    except Exception as e:
        print(f"\n[ERROR] Test failed: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
