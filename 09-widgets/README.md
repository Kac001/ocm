# 09 · 控件文档索引

> 每个文件对应一个 `Item Type`。先读 `03-constraints.md` 与 `08-widgets-common.md`。

| 家族 | Type | 中文 | 状态 | 可用 |
|---|---|---|---|---|
| f1-basic | `Rect` | 矩形 | verified | ✅ |
| f1-basic | `RoundRect` | 圆角矩形 | verified | ✅ |
| f1-basic | `Ellipse` | 椭圆 | verified | ✅ |
| f1-basic | `Line` | 线 | verified | ✅ |
| f2-text | `Text` | 静态文本 | verified | ✅ |
| f2-input | `Input` | 输入/动态文本 | verified | ✅ |
| f2-text | `TextScrolling` | 滚动文本 | tbd | ✅ |
| f2-text | `Clock` | 时钟 | verified | ✅ |
| f2-text | `KbInput` | 键盘输入 | verified | ✅ |
| f2-text | `KbLimits` | 键盘限制 | verified | ✅ |
| f2-text | `QRCode` | 二维码 | tbd | ✅ |
| f3-button | `AssignBtn` | 赋值按钮 | verified | ✅ |
| f3-button | `BitButton` | 位按钮 | verified | ✅ |
| f3-button | `CheckBtn` | 复选按钮 | verified | ✅ |
| f3-button | `InchingBtn` | 点动按钮 | verified | ✅ |
| f3-button | `KeyBtn` | 键码按钮 | verified | ✅ |
| f3-button | `LinkBtn` | 跳转按钮 | verified | ✅ |
| f3-button | `MenuBtn` | 菜单按钮 | verified | ✅ |
| f3-button | `MenuItem` | 菜单项 | verified | ✅ |
| f3-button | `SpinBtn` | 步进按钮 | verified | ✅ |
| f4-display | `Bar` | 条形图 | tbd | ✅ |
| f4-display | `BitLamp` | 位指示灯 | tbd | ✅ |
| f4-display | `BitFieldMultiStatusLamp` | 位域多状态灯 | tbd | ✅ |
| f4-display | `Canvas` | 画布 | tbd | ✅ |
| f4-display | `Image` | 静态图片 | verified | ✅ |
| f4-display | `ImageDyn` | 动态图片 | verified | ✅ |
| f4-display | `ImageSwipe` | 滑动图片 | tbd | ✅ |
| f4-display | `Pointer` | 指针/仪表 | verified | ✅ |
| f4-display | `Progress` | 进度条 | verified | ✅ |
| f4-display | `Slider` | 滑块 | tbd | ✅ |
| f4-display | `TrendChart` | 趋势图 | verified | ✅ |
| f4-display | `Timer1` | 定时器 | verified | ✅ |
| f5-unsupported | `Animation` | 动画 | tbd | ❌ |
| f5-unsupported | `Touch` | 触摸 | tbd | ❌ |

## 状态说明

- **verified**：真实样本中存在完整 XML，可对照。
- **tbd**：字段来自 `pcl.dll` Tag 导出或 Web schema，样本未覆盖；生成前后都需验证。

## 按家族文件

- **基础图形（f1-basic）**：[矩形](f1-rect.md)、[圆角矩形](f1-roundrect.md)、[椭圆](f1-ellipse.md)、[线](f1-line.md)
- **文本（f2-text）**：[静态文本](f2-text.md)、[滚动文本](f2-textscrolling.md)、[时钟](f2-clock.md)、[键盘输入](f2-kbinput.md)、[键盘限制](f2-kblimits.md)、[二维码](f2-qrcode.md)
- **f2-input**：[输入/动态文本](f2-input.md)
- **按钮（f3-button）**：[赋值按钮](f3-assignbtn.md)、[位按钮](f3-bitbutton.md)、[复选按钮](f3-checkbtn.md)、[点动按钮](f3-inchingbtn.md)、[键码按钮](f3-keybtn.md)、[跳转按钮](f3-linkbtn.md)、[菜单按钮](f3-menubtn.md)、[菜单项](f3-menuitem.md)、[步进按钮](f3-spinbtn.md)
- **显示（f4-display）**：[条形图](f4-bar.md)、[位指示灯](f4-bitlamp.md)、[位域多状态灯](f4-bitfieldmultistatuslamp.md)、[画布](f4-canvas.md)、[静态图片](f4-image.md)、[动态图片](f4-imagedyn.md)、[滑动图片](f4-imageswipe.md)、[指针/仪表](f4-pointer.md)、[进度条](f4-progress.md)、[滑块](f4-slider.md)、[趋势图](f4-trendchart.md)、[定时器](f4-timer1.md)
- **不支持的旧类型（f5-unsupported）**：[动画](f5-animation.md)、[触摸](f5-touch.md)
