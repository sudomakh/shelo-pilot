"""Modular interior room — Tales asset pack 2026-12-22. Builder in ../_asset_pack.py.
    blender -b --python build_interior_room.py -- <out dir>"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _asset_pack import build
build("interior_room", sys.argv[sys.argv.index("--") + 1])
