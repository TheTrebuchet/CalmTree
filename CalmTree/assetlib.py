"""Loads the pre-built node groups/materials shipped in assets/materials.blend.

These used to be rebuilt node-by-node in Python on every call (geogroup.py,
barkmat.py, leafmat.py), which is what made the addon so fragile across
Blender versions: every node's socket layout is a moving target. Appending
pre-authored data instead means the node trees are just data, not code that
has to track Blender's node API release to release.
"""

import os

import bpy

_ASSET_BLEND = os.path.join(os.path.dirname(os.path.realpath(__file__)), "assets", "materials.blend")


def ensure_node_group(name):
    if name not in bpy.data.node_groups:
        with bpy.data.libraries.load(_ASSET_BLEND, link=False) as (data_from, data_to):
            data_to.node_groups = [name]
    return bpy.data.node_groups[name]


def ensure_material(name):
    if name not in bpy.data.materials:
        with bpy.data.libraries.load(_ASSET_BLEND, link=False) as (data_from, data_to):
            data_to.materials = [name]
    return bpy.data.materials[name]
