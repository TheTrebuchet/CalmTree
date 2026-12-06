'''
Copyright (C) 2023 Jan Kulczycki
jan.kulczycki1@gmail.com

Created by Jan Kulczycki

    This program is free software: you can redistribute it and/or modify
    it under the terms of the GNU General Public License as published by
    the Free Software Foundation, either version 3 of the License, or
    (at your option) any later version.

    This program is distributed in the hope that it will be useful,
    but WITHOUT ANY WARRANTY; without even the implied warranty of
    MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
    GNU General Public License for more details.

    You should have received a copy of the GNU General Public License
    along with this program.  If not, see <http://www.gnu.org/licenses/>.
'''

import bpy

from .calmtree import *
from .propertygroup import *
from .panel import *
from .uvmaster import *

classes = (
CALMTREE_OT_new,
CALMTREE_OT_update,
CALMTREE_OT_sync,
CALMTREE_OT_default,
CALMTREE_PG_props,
CALMTREE_PT_createmain,
CALMTREE_PT_createadvanced,
CALMTREE_PT_materialsmain,
CALMTREE_PT_createedit,
CALMTREE_OT_leaf,
CALMTREE_OT_mat,
CALMTREE_OT_draw,
CALMTREE_OT_regrow,
CALMTREE_OT_uv)

def register():
    for cls in classes:
        bpy.utils.register_class(cls)

    bpy.types.WindowManager.calmtree_props = bpy.props.PointerProperty(type=propertygroup.CALMTREE_PG_props)

def unregister():
    del bpy.types.WindowManager.calmtree_props

    for cls in reversed(classes):
        bpy.utils.unregister_class(cls)

if __name__ == "__main__":
    register()