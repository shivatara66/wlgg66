"""
blender_cat.py - 用 Blender Python API 程序化生成一只低多边形小猫白模。

不依赖任何外部模型/贴图，全部由基础几何体拼装。

用法：
1. 打开 Blender
2. 切到 Scripting 工作区
3. 打开本文件，点 Run Script
   或命令行：blender --background --python blender_cat.py

会生成一只名为 "Cat" 的小猫，并保存为 cat_lowpoly.blend。
"""

import bpy
import math
from mathutils import Vector


def clear_scene():
    """清空场景里的默认物体"""
    bpy.ops.object.select_all(action="SELECT")
    bpy.ops.object.delete(use_global=False)


def material_white(name="WhiteMat"):
    """创建一个纯白哑光材质（白模用）"""
    mat = bpy.data.materials.new(name=name)
    mat.diffuse_color = (0.85, 0.85, 0.85, 1.0)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    if bsdf:
        bsdf.inputs["Base Color"].default_value = (0.85, 0.85, 0.85, 1.0)
        bsdf.inputs["Roughness"].default_value = 0.8
    return mat


def add_uv_sphere(name, location, scale, segments=16, rings=12):
    bpy.ops.mesh.primitive_uv_sphere_add(
        segments=segments, rings=rings, location=location
    )
    obj = bpy.context.object
    obj.name = name
    obj.scale = scale
    return obj


def add_cone(name, location, radius1, radius2, depth, rotation=(0, 0, 0)):
    bpy.ops.mesh.primitive_cone_add(
        vertices=8,
        radius1=radius1,
        radius2=radius2,
        depth=depth,
        location=location,
        rotation=rotation,
    )
    obj = bpy.context.object
    obj.name = name
    return obj


def add_cylinder(name, location, radius, depth, rotation=(0, 0, 0)):
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=12,
        radius=radius,
        depth=depth,
        location=location,
        rotation=rotation,
    )
    obj = bpy.context.object
    obj.name = name
    return obj


def build_cat(mat):
    parts = []

    # 身体：一个横向拉长的椭球
    body = add_uv_sphere("Body", (0, 0, 0.95), (0.95, 0.55, 0.55))
    parts.append(body)

    # 头：稍大的球，放在身体前端（+Y 方向）
    head = add_uv_sphere("Head", (0, 0.95, 1.45), (0.55, 0.5, 0.5))
    parts.append(head)

    # 耳朵：两个圆锥，微微向外倾斜
    ear_l = add_cone(
        "Ear_L", (0.32, 1.05, 1.95), 0.22, 0.0, 0.45,
        rotation=(math.radians(15), math.radians(-15), 0),
    )
    ear_r = add_cone(
        "Ear_R", (-0.32, 1.05, 1.95), 0.22, 0.0, 0.45,
        rotation=(math.radians(15), math.radians(15), 0),
    )
    parts += [ear_l, ear_r]

    # 四条腿：圆柱
    leg_positions = [
        (0.55, 0.55, 0.4),
        (0.55, -0.55, 0.4),
        (-0.55, 0.55, 0.4),
        (-0.55, -0.55, 0.4),
    ]
    for i, pos in enumerate(leg_positions, 1):
        leg = add_cylinder("Leg_%d" % i, pos, 0.14, 0.8)
        parts.append(leg)

    # 尾巴：几段圆柱沿弧线排列
    tail_points = [
        (0, -0.95, 1.05),
        (0, -1.3, 1.25),
        (0, -1.55, 1.6),
        (0, -1.6, 1.95),
    ]
    for i in range(len(tail_points) - 1):
        p1 = Vector(tail_points[i])
        p2 = Vector(tail_points[i + 1])
        mid = (p1 + p2) / 2
        direction = p2 - p1
        depth = direction.length
        rotation = direction.to_track_quat("Z", "Y").to_euler()
        seg = add_cylinder("Tail_%d" % (i + 1), mid, 0.1, depth, rotation=rotation)
        parts.append(seg)

    # 给所有部件上白模材质
    for obj in parts:
        obj.data.materials.append(mat)

    # 把所有部件打组成一个父对象，方便整体移动
    bpy.ops.object.empty_add(type="PLAIN_AXES", location=(0, 0, 0))
    root = bpy.context.object
    root.name = "Cat"
    for obj in parts:
        obj.parent = root

    return root, parts


def main():
    clear_scene()
    mat = material_white()
    root, parts = build_cat(mat)

    # 加一点简单灯光和相机，方便直接预览
    bpy.ops.object.light_add(type="AREA", location=(4, -4, 8))
    light = bpy.context.object
    light.name = "KeyLight"
    light.data.energy = 800

    bpy.ops.object.camera_add(location=(5, -6, 4))
    cam = bpy.context.object
    cam.name = "Camera"
    direction = Vector((0, 0, 1)) - cam.location
    cam.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()
    bpy.context.scene.camera = cam

    # 保存工程
    out_path = "//cat_lowpoly.blend"
    bpy.ops.wm.save_as_mainfile(filepath=out_path)
    print("Done! 生成了 %d 个部件，已保存 %s" % (len(parts), out_path))


if __name__ == "__main__":
    main()
