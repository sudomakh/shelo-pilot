"""Flood plane (murky, raised) — Tales asset pack 2026-12-22. Builder in ../_asset_pack.py.
    blender -b --python build_flood_plane.py -- <out dir>"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _asset_pack import build
build("flood_plane", sys.argv[sys.argv.index("--") + 1])
