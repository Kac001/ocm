# 主题素材（assets/themes）

来源：原版套件 `visual_ocm_release_v35(2025_01_07)/themes/` 的 65 张图片素材（其中 5 张 `button/circle/*.ico` 已转为 PNG 便于 OCM 使用），作为 AI 生成工程图片时的兜底素材库。

## 内容

```text
assets/themes/
├── button/
│   ├── circle/   # 5 张圆形按钮
│   └── square/   # 36 张方形按钮
├── image/
│   └── semi_color/ # 10 张半透明/色块素材
├── pointer/      # pointer1.png、pointer2.PNG
└── slider/       # 12 张滑块上/下/左右状态图
```

## 用法

- 生成工程时可从中选择合适素材复制到 `<project>/images/`，并登记到 `<Images>`（`Width/Height` 按实际图片尺寸）。
- 这些素材只用于按钮外观/装饰/图标；**参数控件（Input/SpinBtn/CheckBtn/BitButton/Slider/Progress 等）必须使用真实控件，不能用图片代替**（`[C-712]`）。
- 也可以使用 AI 图像生成或程序化绘制产出新图片（`[C-710]`–`[C-715]`）。
