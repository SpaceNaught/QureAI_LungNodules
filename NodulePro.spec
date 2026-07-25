# -*- mode: python ; coding: utf-8 -*-
from PyInstaller.utils.hooks import collect_all

block_cipher = None

# Collect all PIL/Pillow files
pil_datas, pil_binaries, pil_hiddenimports = collect_all('PIL')

# Analysis: collect all files and dependencies
a = Analysis(
    ['QureAI_LungNodules.py'],
    pathex=[],
    binaries=pil_binaries,
    datas=[
        # Include data directory (will be created if doesn't exist)
        ('data', 'data'),
        # Include welcome image
        ('welcome.png', '.'),
    ] + pil_datas,
    hiddenimports=[
        'PyQt5',
        'PyQt5.QtCore',
        'PyQt5.QtGui',
        'PyQt5.QtWidgets',
        'PIL',
        'PIL.Image',
        'PIL.ImageQt',
        'PIL.ImageDraw',
        'PIL.ImageFilter',
        'PIL.ImageOps',
        'numpy',
        'numpy.core',
        'numpy.core._methods',
        'json',
        'logging',
        'datetime',
        'pathlib',
        'glob',
        'random',
    ] + pil_hiddenimports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

# PYZ: compressed archive of Python modules
pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

# EXE: single executable file
exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.datas,
    [],
    name='NodulePro',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,  # Hide console window (GUI app)
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=None,  # Add icon path here if you have one (e.g., 'icon.ico')
)
