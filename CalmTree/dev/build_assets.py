"""Regenerates assets/materials.blend from the node-group generator scripts
in this folder.

The runtime addon (geogroup.py, barkmat.py, leafmat.py) no longer builds
node trees in Python - it appends them from assets/materials.blend. These
dev/*_gen.py files are the editable source for that file: run this script
through Blender to rebuild it after changing a generator.

IMPORTANT: run this with Blender 4.2.0 (the manifest's blender_version_min),
not a newer version. A .blend saved by a newer Blender can't be opened by
an older one (file-format versioning is forward-only), so building with
anything newer than 4.2.0 would silently break the addon for anyone still
on 4.2.x. Newer Blenders can always read a file an older one wrote, so 4.2.0
is both the floor and the only version that's actually safe to build with.

Usage:
    blender-4.2.0 -b --python dev/build_assets.py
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
# compress=False: a zstd-compressed .blend (Blender's default) can't be read
# by Blender versions old enough to still use the previous compression
# scheme. Uncompressed is a few hundred KB bigger but reads everywhere.
bpy.data.libraries.write(out_path, datablocks, fake_user=True, compress=False)
print("Wrote", out_path)
