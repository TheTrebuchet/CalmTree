from .assetlib import ensure_node_group, ensure_material


def barkgroup_node_group():
    """Appends the pre-built BarkGroup shader node group. Kept as a function
    so existing call sites don't need to change.
    """
    ensure_node_group("BarkGroup")


def calmtree_bark_node_group(mat=None):
    """Returns the shared CalmTreeBark material, appending it if needed.

    `mat` is accepted and ignored: the old signature built nodes into a
    material the caller had already created, but a material's node_tree
    can't be swapped after creation, so callers should use the returned
    material instead of the one they passed in.
    """
    return ensure_material("CalmTreeBark")
