from .assetlib import ensure_node_group, ensure_material


def leafnode_node_group():
    """Appends the pre-built leafnode shader node group. Kept as a function
    so existing call sites don't need to change.
    """
    ensure_node_group("leafnode")


def leaf_node_group(name, rgb):
    """Returns a new per-species leaf material: a copy of the shared
    CalmTreeLeaf template, recolored via its Group node's Color input.

    The old signature mutated a material the caller had already created,
    but a material's node_tree can't be swapped after creation, so this
    takes the target material name instead and returns the new material.
    """
    template = ensure_material("CalmTreeLeaf")
    mat = template.copy()
    mat.name = name
    group_node = next(n for n in mat.node_tree.nodes if n.type == 'GROUP')
    group_node.inputs[0].default_value = rgb
    return mat
