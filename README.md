# wlgg66

练手仓库 - 测试 GitHub 连接和各种小项目。

## 项目简介

`blender_cat.py` 是一个使用 Blender Python API 程序化生成低多边形小猫白模的小脚本。它不依赖外部模型或贴图，所有部件都由基础几何体拼装，适合用来练习 Blender 脚本、对象层级和材质设置。

## 项目结构

```text
wlgg66/
├── README.md
├── blender_cat.py   # 小猫白模生成脚本
└── .gitignore       # 忽略 Blender 生成的临时文件
```

## 环境要求

- Blender 3.6 或更高版本
- 无需安装额外的 Python 包

## 使用方法

### 在 Blender 中运行

1. 打开 Blender，切换到 **Scripting** 工作区。
2. 打开 `blender_cat.py`。
3. 点击 **Run Script**。

### 使用命令行运行

```bash
blender --background --python blender_cat.py
```

运行成功后，会在当前工程目录生成 `cat_lowpoly.blend`。

## 模型内容

生成的小猫包含：

- 椭球身体
- 球体头部
- 锥形耳朵
- 四条圆柱腿
- 分段圆柱尾巴
- 白模材质
- 简单灯光和相机

所有部件都会挂到名为 `Cat` 的空对象下，方便整体移动、缩放或旋转。

## 自定义

可以在 `blender_cat.py` 的 `build_cat()` 函数中调整模型：

- 修改 `add_uv_sphere()` 的 `scale` 参数改变身体和头部比例。
- 修改 `leg_positions` 调整四条腿的位置。
- 修改 `tail_points` 改变尾巴长度和弯曲方向。
- 修改 `material_white()` 中的颜色和粗糙度。

## 说明

`.blend`、`.blend1` 等 Blender 生成文件已被 `.gitignore` 忽略，不会误提交到仓库。
