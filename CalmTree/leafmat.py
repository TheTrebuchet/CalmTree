from .assetlib import ensure_material


def leaf_node_group(name, rgb):
    """Returns a new per-species leaf material: a copy of the shared
    CalmTreeLeaf template, recolored via its Group node's Color input.
    """
    template = ensure_material("CalmTreeLeaf")
    mat = template.copy()
    mat.name = name
    group_node = next(n for n in mat.node_tree.nodes if n.type == 'GROUP')
    group_node.inputs[0].default_value = rgb
    return mat
