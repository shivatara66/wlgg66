# wlgg66

练手仓库 - 测试 GitHub 连接和各种小项目。

## 内容

- `blender_cat.py` - 用 Blender Python API 程序化生成一只低多边形小猫白模。不依赖外部模型/贴图，全部由基础几何体拼装。运行后生成 `cat_lowpoly.blend`。

### 用法

1. 打开 Blender，切到 Scripting 工作区
2. 打开 `blender_cat.py`，点 Run Script
3. 或命令行：`blender --background --python blender_cat.py`

生成的小猫包含：椭球身体、球头、锥形耳朵、四条圆柱腿、分段圆柱尾巴，全部打组在 `Cat` 空对象下，附带灯光和相机。
