"""Regenerates assets/materials.blend from the node-group generator scripts
in this folder.

The runtime addon (geogroup.py, barkmat.py, leafmat.py) no longer builds
node trees in Python - it appends them from assets/materials.blend. These
dev/*_gen.py files are the editable source for that file: run this script
through Blender to rebuild it after changing a generator.

Usage:
    blender -b --python dev/build_assets.py
"""

import os
import sys

import bpy

_DEV_DIR = os.path.dirname(os.path.realpath(__file__))
_ADDON_DIR = os.path.dirname(_DEV_DIR)
sys.path.insert(0, _DEV_DIR)

import geogroup_gen
import barkmat_gen
import leafmat_gen

geogroup_gen.CalmTree_nodegroup_exec()
barkmat_gen.barkgroup_node_group()

bark_material = bpy.data.materials.new("CalmTreeBark")
bark_material.use_nodes = True
barkmat_gen.calmtree_bark_node_group(bark_material)

leafmat_gen.leafnode_node_group()

leaf_template = bpy.data.materials.new("CalmTreeLeaf")
leaf_template.use_nodes = True
# Placeholder color for the template; real per-species leaf materials are
# copies of this with their Color input overwritten at runtime.
leafmat_gen.leaf_node_group(leaf_template, (0.1369853913784027, 0.1911628544330597, 0.009205194190144539, 1.0))

datablocks = {
    bpy.data.node_groups["CalmTree_nodegroup"],
    bpy.data.materials["CalmTreeBark"],
    bpy.data.materials["CalmTreeLeaf"],
}

out_path = os.path.join(_ADDON_DIR, "assets", "materials.blend")
bpy.data.libraries.write(out_path, datablocks, fake_user=True, compress=True)
print("Wrote", out_path)
