# Quick Start Guide

## 🚀 Launch the Application

```bash
cd "D:\Documents\QureAI_LungNodules"
python QureAI_LungNodules.py
```

You'll see a window with two buttons:
- **📝 Data Labeling Mode** - Annotate lung nodules
- **🎮 Practice Game Mode** - Test your skills

## 📝 Labeling Your First Nodule

1. Click "📝 Data Labeling Mode"
2. Click "Select Dataset Folder"
3. Navigate to: `C:\Users\Charit\Desktop\Radiology Res\Research\QureAI_Nodules\QureAI_Images`
4. You'll see XR_### (left) and CT_### (right) side-by-side
5. **Draw circular ROI on the X-ray:**
   - Click on nodule center
   - Drag outward to set radius
   - Release mouse
6. **Set difficulty:** Click a star rating (1-5)
7. Click "Next" to save and continue

**Your dataset has 51 image pairs ready to annotate!**

## 🎮 Playing the Game

1. **First, label at least one image** (see above)
2. Click "🎮 Practice Game Mode"
3. Look at the X-ray and click where you think the nodule is
4. Click "Submit Answer"
5. See how you did:
   - ✓ Green circle = Correct ROI
   - ✗ Red marker = Your guess
   - CT scan appears for reference
6. Click "Next Question"

## 💾 Where Your Data is Saved

```
D:\Documents\QureAI_LungNodules\data\
├── annotations\annotations\*.json  - Annotation metadata
├── masks\nodulemask_*.png          - ROI masks
└── progress\sessions\*.json        - Game scores
```

## ⚠️ Troubleshooting

**Application won't start?**
```bash
pip install -r requirements.txt
```

**No images showing up?**
- Make sure you select the folder containing XR_###.jpg and CT_###.png files
- Your dataset folder should contain files like: XR_101.jpg, CT_101.png, etc.

**Game mode says "No annotations"?**
- Label at least one image in Labeling Mode first

## 📊 Your Dataset

**Location**: `C:\Users\Charit\Desktop\Radiology Res\Research\QureAI_Nodules\QureAI_Images`

**Status**: ✓ 51 matched pairs found and ready to use!

Sample pairs:
- XR_101.jpg + CT_101.png
- XR_103.jpg + CT_103.png
- XR_104.jpg + CT_104.png
- ... and 48 more!

## 🎯 Tips

- **Labeling**: Right-click to clear a mistake
- **Labeling**: Window will auto-save when you close it
- **Game**: Click as accurately as possible - you must click INSIDE the circle to score
- **Game**: Harder nodules (more stars) are worth the same 1 point

## 🔍 Testing

Want to verify everything works?
```bash
python test_core.py
```

This confirms:
- ✓ Dataset found (51 pairs)
- ✓ ROI calculations working
- ✓ Save/load functioning

## 📞 Need Help?

Check the log file for detailed errors:
```
D:\Documents\QureAI_LungNodules\qureai_nodules.log
```

Happy nodule hunting! 🫁
