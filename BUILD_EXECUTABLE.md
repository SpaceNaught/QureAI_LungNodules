# Building Standalone Executable

This document explains how to build a standalone executable for NodulePro.

## Quick Start

The executable has already been built and is located at:
```
dist/NodulePro.exe
```

You can distribute this single file (52MB) to users who don't have Python installed.

## Rebuilding the Executable

If you make changes to the code and want to rebuild:

1. **Install PyInstaller** (if not already installed):
   ```bash
   pip install pyinstaller
   ```

2. **Build the executable**:
   ```bash
   python -m PyInstaller NodulePro.spec --clean
   ```

   **Important**: Use `python -m PyInstaller` instead of just `pyinstaller` to ensure you're using the correct Python environment with all dependencies.

3. **Find the executable**:
   The new executable will be in `dist/NodulePro.exe`

## Build Configuration

The build is configured in `NodulePro.spec` with the following settings:

- **Single File**: Everything bundled into one executable
- **No Console**: GUI-only application (no console window)
- **Included Data**: The `data` folder is bundled with the executable
- **Hidden Imports**: PyQt5, PIL, numpy, and other dependencies
- **Compression**: UPX compression enabled for smaller file size

## Distribution

To distribute the application:

1. Copy `dist/NodulePro.exe` to the target machine
2. The executable is completely standalone - no Python or dependencies needed
3. The application will create a `data` folder in the same directory as the executable for storing:
   - Annotations
   - Masks
   - Game progress/sessions

## Customization

### Adding an Icon

To add a custom icon to the executable:

1. Create or obtain a `.ico` file (Windows icon file)
2. Place it in the project directory (e.g., `icon.ico`)
3. Edit `NodulePro.spec` and change:
   ```python
   icon=None,  # Change to icon='icon.ico'
   ```
4. Rebuild the executable

### Including Additional Files

To include additional files (images, config files, etc.):

1. Edit `NodulePro.spec`
2. Add entries to the `datas` list:
   ```python
   datas=[
       ('data', 'data'),
       ('additional_folder', 'additional_folder'),  # Add this
   ],
   ```
3. Rebuild the executable

## Troubleshooting

### Executable Won't Run

1. Check Windows Defender/Antivirus - they may flag the executable as suspicious
2. Run from command line to see error messages:
   ```bash
   dist\NodulePro.exe
   ```

### Missing Dependencies

If you add new Python packages to the project:

1. Add them to `requirements.txt`
2. Add them to the `hiddenimports` list in `NodulePro.spec`
3. Rebuild

### Large File Size

The executable is 52MB because it includes:
- Python interpreter (Python 3.13)
- PyQt5 framework
- PIL/Pillow image library
- NumPy library
- All application code
- Bundled data folder

To reduce size:
- Remove unused imports from the code
- Exclude unnecessary PyQt5 modules in the spec file
- Exclude unused PIL plugins in the spec file
- Use UPX compression (already enabled)

## Build Warnings

You may see warnings during build:
- `Hidden import 'numpy.core._methods' not found` - Not critical, numpy still works
- `Hidden import "sip" not found` - Not critical for PyQt5 functionality
- `Library not found: liblzma.dll/LIBBZ2.dll` - Optional compression libraries (only when using old Python environment)

These warnings are common and don't affect the executable's functionality.

## Important Note About Python Environment

The build must use **Python 3.13** (or the version where you have Pillow installed). If you see `PIL.Image not found` errors, it means PyInstaller is using a different Python environment. Always use:

```bash
python -m PyInstaller NodulePro.spec --clean
```

This ensures the correct Python interpreter is used.

## Testing

To test the executable:

1. Navigate to a different directory (not the project folder)
2. Run `dist\NodulePro.exe`
3. Verify all features work:
   - Welcome screen loads
   - Mode selection works
   - Labeling mode can load datasets
   - Game mode functions correctly
   - Progress window displays data

## System Requirements

The executable requires:
- **OS**: Windows 10/11 (64-bit)
- **RAM**: 2GB minimum, 4GB recommended
- **Disk**: 100MB free space for application + data
- **Display**: 800x900 minimum resolution
