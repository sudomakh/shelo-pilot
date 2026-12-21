"""Townhouse front B (2 floors) — Tales asset pack 2026-12-22. Builder in ../_asset_pack.py.
    blender -b --python build_street_townhouse_b.py -- <out dir>"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _asset_pack import build
build("street_townhouse_b", sys.argv[sys.argv.index("--") + 1])
