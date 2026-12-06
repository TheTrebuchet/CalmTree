"""Exercises every CalmTree operator across every leaf species, headless.

Run after installing+enabling the built extension, e.g.:
    blender -b --command extension build --source-dir CalmTree --output-dir /tmp
    blender -b --command extension install-file --repo user_default --enable /tmp/calmtree-*.zip
    blender -b --python-exit-code 1 --python tests/smoke_test.py

--python-exit-code 1 is required: Blender otherwise always exits 0 from
--python, regardless of whether the script raised. Exits non-zero (and
prints the tracebacks) if any operator call raises.
"""

import bpy
import traceback

errors = []


def run(fn, *args, **kwargs):
    try:
        fn(*args, **kwargs)
    except Exception:
        errors.append(traceback.format_exc())


run(bpy.ops.object.tree_create)
run(bpy.ops.object.tree_sync)
run(bpy.ops.object.tree_leaf)
run(bpy.ops.object.tree_mat)
run(bpy.ops.object.tree_uv)

# tree_regrow expects the active object to be a hand-drawn bezier curve
# (as tree_draw creates), not the tree mesh itself - regrowing straight
# from the generated mesh feeds thousands of points into the branch
# algorithm instead of the handful a real curve would have.
run(bpy.ops.object.tree_draw)
run(bpy.ops.object.tree_regrow)
run(bpy.ops.object.tree_default)

wm = bpy.data.window_managers["WinMan"]
props = wm.calmtree_props
enum_items = props.bl_rna.properties["leafchoice"].enum_items.keys()
for leaf in enum_items:
    if leaf == "custom":
        continue
    props.leafchoice = leaf
    run(bpy.ops.object.tree_leaf)
    run(bpy.ops.object.tree_mat)

if errors:
    print("ERRORS:")
    for e in errors:
        print(e)
    raise SystemExit(1)

print("ALL OK")
