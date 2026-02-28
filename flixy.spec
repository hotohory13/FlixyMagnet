# -*- mode: python ; coding: utf-8 -*-


a = Analysis(
    ['flixy.py'],
    pathex=[],
    binaries=[],
    datas=[('background_image.jpg', '.'), ('background_music.mp3', '.'), ('logo.png', '.'), ('Picture1.ico', '.'), ('fig', 'fig')],
    hiddenimports=[],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name='flixy',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=['Picture1.ico'],
)
