from .assetlib import ensure_node_group


def CalmTree_nodegroup_exec():
    """Appends the pre-built CalmTree_nodegroup geometry-node group from
    assets/materials.blend. Kept as a function (rather than inlining the
    ensure_node_group call) so existing call sites don't need to change.
    """
    ensure_node_group("CalmTree_nodegroup")
