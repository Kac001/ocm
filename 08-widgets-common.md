# 08 · 控件公共规则与类型总表

> 先读 `03-constraints.md`（`[C-50x]`）。逐控件字段见 `09-widgets/`。

## 1. 类型总表（34 种 Type，其中 32 种可用）

| 家族 | Type | 中文 | 状态 | 文档 |
|---|---|---|---|---|
| 基础图形 | `Rect` | 矩形 | ✅ | `09-widgets/f1-rect.md` |
| 基础图形 | `RoundRect` | 圆角矩形 | ✅ | `09-widgets/f1-roundrect.md` |
| 基础图形 | `Ellipse` | 椭圆 | ✅ | `09-widgets/f1-ellipse.md` |
| 基础图形 | `Line` | 线 | ✅ | `09-widgets/f1-line.md` |
| 文本 | `Text` | 静态文本 | ✅ | `09-widgets/f2-text.md` |
| 文本 | `Input` | 输入/动态文本 | ✅ | `09-widgets/f2-input.md` |
| 文本 | `TextScrolling` | 滚动文本 | ⚠️ 字段 TBD | `09-widgets/f2-textscrolling.md` |
| 文本 | `Clock` | 时钟 | ✅ | `09-widgets/f2-clock.md` |
| 文本 | `KbInput` | 键盘输入（键盘内部） | ✅ | `09-widgets/f2-kbinput.md` |
| 文本 | `KbLimits` | 键盘限制（键盘内部） | ✅ | `09-widgets/f2-kblimits.md` |
| 文本 | `QRCode` | 二维码 | ⚠️ 未实测 | `09-widgets/f2-qrcode.md` |
| 按钮 | `AssignBtn` | 赋值按钮 | ✅ | `09-widgets/f3-assignbtn.md` |
| 按钮 | `BitButton` | 位按钮 | ✅ | `09-widgets/f3-bitbutton.md` |
| 按钮 | `CheckBtn` | 复选按钮 | ✅ | `09-widgets/f3-checkbtn.md` |
| 按钮 | `InchingBtn` | 点动按钮 | ✅ | `09-widgets/f3-inchingbtn.md` |
| 按钮 | `KeyBtn` | 键码按钮 | ✅ | `09-widgets/f3-keybtn.md` |
| 按钮 | `LinkBtn` | 跳转按钮 | ✅ | `09-widgets/f3-linkbtn.md` |
| 按钮 | `MenuBtn` | 菜单按钮 | ✅ | `09-widgets/f3-menubtn.md` |
| 按钮 | `MenuItem` | 菜单项 | ✅ | `09-widgets/f3-menuitem.md` |
| 按钮 | `SpinBtn` | 步进按钮 | ✅ | `09-widgets/f3-spinbtn.md` |
| 显示 | `Bar` | 条形图 | ⚠️ 未实测 | `09-widgets/f4-bar.md` |
| 显示 | `BitLamp` | 位指示灯 | ⚠️ 未实测 | `09-widgets/f4-bitlamp.md` |
| 显示 | `BitFieldMultiStatusLamp` | 位域多状态灯 | ⚠️ 未实测 | `09-widgets/f4-bitfieldmultistatuslamp.md` |
| 显示 | `Canvas` | 画布 | ⚠️ 未实测 | `09-widgets/f4-canvas.md` |
| 显示 | `Image` | 静态图片 | ✅ | `09-widgets/f4-image.md` |
| 显示 | `ImageDyn` | 动态图片 | ✅ | `09-widgets/f4-imagedyn.md` |
| 显示 | `ImageSwipe` | 滑动图片 | ⚠️ 字段 TBD | `09-widgets/f4-imageswipe.md` |
| 显示 | `Pointer` | 指针/仪表 | ✅ | `09-widgets/f4-pointer.md` |
| 显示 | `Progress` | 进度条 | ✅ | `09-widgets/f4-progress.md` |
| 显示 | `Slider` | 滑块 | ⚠️ 字段 TBD | `09-widgets/f4-slider.md` |
| 显示 | `TrendChart` | 趋势图 | ✅（多通道 TBD） | `09-widgets/f4-trendchart.md` |
| 显示 | `Timer1` | 定时器 | ✅ | `09-widgets/f4-timer1.md` |
| 不支持 | `Animation` | 动画 | ❌ 本版不接受（`[D-01]`） | `09-widgets/f5-animation.md` |
| 不支持 | `Touch` | 触摸 | ❌ 本版不接受（`[D-01]`） | `09-widgets/f5-touch.md` |

> ✅ = 真实样本中有完整 XML 字段可对照；⚠️ = 字段来自 `pcl.dll` Tag 导出/历史 schema，未在样本中实测，生成前需按 `21-discrepancies.md` 核对。

## 2. 公共字段（前缀）

除 `Line` 外，所有控件前缀顺序固定：

```xml
<Item Type="Rect">
  <Locked>false</Locked>   <!-- bool -->
  <Name />                 <!-- 名称，可空 -->
  <ID>872</ID>             <!-- 全 Items 唯一 -->
  <X>0</X> <Y>0</Y>        <!-- 左上角坐标（像素） -->
  <Width>100</Width> <Height>40</Height>
  ...类型特有字段...
</Item>
```

`Line` 的顺序不同（`ID` 在前，无 `Name/Width/Height`）：

```xml
<Item Type="Line">
  <ID>499</ID><Locked>false</Locked>
  <X1>0</X1><Y1>0</Y1><X2>100</X2><Y2>0</Y2>
  <Color>0xFF000000</Color>
</Item>
```

## 3. 字段类型与命名

| 元数据 | 含义 | 示例 |
|---|---|---|
| `int` | 十进制整数 | `X`, `Height`, `Interval` |
| `bool` | `true` / `false` | `Locked`, `Filled`, `Wrap` |
| `color` | `0xAARRGGBB` | `Color`, `BkColor`, `FgColor` |
| `text` | 字符串（可空） | `Name`, `Text`, `Label` |
| `hex` | `0x` 前缀十六进制 | `LCID`, `BitMask`, `Code` |
| `enum` | 固定枚举 | `Align`, `BkMode`, `Direction` |
| `struct` | 子元素 | `Bk`, `LookAndFeel`, `Link`, `Ticks` |
| `image-ref` | 图片引用结构 `{ID, Checked, Src}` | `File`, `Image`, `PointerImage` |

## 4. 寄存器绑定（`Reg`）

样本中需要 `Reg` 的类型：

`Input`、`ImageDyn`、`ImageSwipe`、`Progress`、`Slider`、`Pointer`、`BitLamp`、`BitFieldMultiStatusLamp`、`BitButton`、`CheckBtn`、`Timer1`、`SpinBtn`、`AssignBtn`、`LinkBtn`(仅跳转/数据场景见文档)、`MenuBtn`(Menu 而非 Reg)、`MenuItem`、`Canvas`、`Bar`、`BitField…`、`QRCode`、`TextScrolling`。

> 完整必填列表以各类文档“必需字段”为准；生成后按 `[C-509]` 校验 `Reg` 存在。

## 5. 文本类公共字段

适用于 `Text`、`Input`、`Clock`、`TextScrolling`、`KbInput`、`KbLimits`（后两者样本字段：`...,Color,BkColor,Text`，仅用于键盘 Items）：

```xml
<Font>16</Font>          <!-- 字体 ID，必须存在于 fonts.xml -->
<MarginH>0</MarginH>     <!-- 水平边距 -->
<MarginV>0</MarginV>     <!-- 垂直边距 -->
<LineGap>0</LineGap>     <!-- 行间距 -->
<CharGap>0</CharGap>     <!-- 字符间距 -->
<Align>TopLeft</Align>   <!-- 对齐 -->
<BkMode>Trans</BkMode>   <!-- Trans / Color / Image -->
<Color>0xFF000000</Color>
<Text>...</Text>
<BkColor>0xFF000000</BkColor>  <!-- 仅 BkMode=Color 时样本出现 -->
```

`Align` 样本枚举（顶层文本类）：`TopLeft`、`TopCenter`、`TopRight`；完整 9 值来自 schema，但生成时**只用样本已验证的 `Top*` 三值**，除非用户明确要求并验证。

**`[C-515]` 对齐方式必填规则**：所有带 `Align` 的控件与 `LookAndFeel/*/Text/Effect/Align` **必须写非空合法值**，不能省略。选择依据：

| 场景 | 控件/字段 | 推荐值 |
|---|---|---|
| 普通标签、说明文字、多行文本 | `Text`/`Input` 顶层 `Align` | `TopLeft` |
| 卡片/面板标题、居中提示 | `Text` 顶层 `Align` | `TopCenter` |
| 顶栏时间、右侧状态/右对齐数值 | `Clock`/`Text`/`Input` | `TopRight` |
| 数值输入框（居中显示） | `Input` 顶层 `Align` | `TopCenter` |
| 普通按钮文字 | `LookAndFeel/*/Text/Effect/Align` | `Center` |
| 菜单/列表项文字 | `LookAndFeel/*/Text/Effect/Align` | `MiddleLeft`（样本出现） |
| 无法判断的兜底 | 文本 / 输入 / 按钮 | `TopLeft` / `TopCenter` / `Center` |

`BkMode`：`Trans`（透明）、`Color`（纯色背景）、`Image`（背景图，结构见 `10-images-fonts.md`，样本极少）。

## 6. 外观结构 `LookAndFeel`

按钮类（`AssignBtn`、`BitButton`、`CheckBtn`、`InchingBtn`、`KeyBtn`、`LinkBtn`、`MenuBtn`、`MenuItem`、`SpinBtn`）可带：

```xml
<LookAndFeel>
  <Normal>
    <Image><ID>9319</ID><Checked>true</Checked><Src>xxx.PNG</Src></Image>
    <Text>
      <Label>文本</Label>
      <Padding><Left>0</Left><Top>0</Top><Right>0</Right><Bottom>0</Bottom></Padding>
      <Effect Class=".solid">
        <Vertical>false</Vertical>
        <RightToLeft>false</RightToLeft>
        <Align>Center</Align>
        <Font>
          <Size>42</Size><Style>1</Style><Unit>Pixel</Unit><Family>楷体</Family>
        </Font>
        <Color>0xFFFFFF</Color>
      </Effect>
    </Text>
  </Normal>
  <Pressed>
    <!-- 同结构；可只含 Image 或 Text -->
  </Pressed>
</LookAndFeel>
```

- `LookAndFeel` 可以是自闭合 `<LookAndFeel />`（样本大量存在）。
- 完整结构与字段顺序见 `20-template-schema.md` 与 `21-discrepancies.md`（`D-05`）。

### 6.1 按钮文字：禁止纯文本 LookAndFeel（`[C-524]`）

**实测结论**：`LookAndFeel/Normal|Pressed/Text` 只有在同一状态**存在 `<Image>`（带 Src）**时，才会在演示/设备模式渲染；如果按钮只有 `LookAndFeel/Text` 而没有 `Image`：

- 编辑模式：文字可见（PC 编辑器用系统字体绘制）；
- 演示模式/设备：**文字消失**（Simulator 走按钮皮肤绘制路径，无 Image 不画 LookAndFeel Text）。

因此生成时二选一：

```xml
<!-- 方案 A（推荐）：LookAndFeel 留空，文案用独立 Text（位图字体，稳定显示） -->
<Item Type="LinkBtn">
  <Locked>false</Locked><Name /><ID>100</ID>
  <X>300</X><Y>330</Y><Width>200</Width><Height>60</Height>
  <Link><Ctrl>65536</Ctrl><Target>1</Target></Link>
  <LookAndFeel />
</Item>
<!-- Text 放在 RoundRect/Rect 背景之前（L2 在 L4 之前），确保在金色按钮背景之上 -->
<Item Type="Text">
  <Locked>false</Locked><Name /><ID>101</ID>
  <X>300</X><Y>330</Y><Width>200</Width><Height>60</Height>
  <Font>17</Font><MarginH>0</MarginH><MarginV>0</MarginV><LineGap>0</LineGap><CharGap>0</CharGap>
  <Align>TopCenter</Align><BkMode>Trans</BkMode><Color>0x102A43</Color><Text>开  始</Text>
</Item>
```

```xml
<!-- 方案 B：Normal 与 Pressed 都提供 Image（高引用 ID），Text 才能放进 LookAndFeel -->
<Item Type="LinkBtn">
  ...
  <LookAndFeel>
    <Normal>
      <Image><ID>9000</ID><Checked>true</Checked><Src>btn_start.png</Src></Image>
      <Text><Label>开  始</Label>...<Effect><Align>Center</Align>...</Effect></Text>
    </Normal>
    <Pressed>
      <Image><ID>9001</ID><Checked>true</Checked><Src>btn_start_p.png</Src></Image>
      <Text>...</Text>
    </Pressed>
  </LookAndFeel>
</Item>
```

- 禁止“只有 `LookAndFeel/Text`、没有 `Image`”的按钮写法。
- 独立 `Text` 叠加时注意层级：`Text` 必须在按钮背景 `RoundRect/Rect` 之前（XML 更靠前）；如果按钮带不透明 `LookAndFeel/Image`，独立 Text 需排在按钮 Item 之前，或改用方案 B。
- `Effect Class=".solid"` 为样本固定值；其他 Class **TBD**。
- 字体 `Style` 样本出现 `0`/`1`（位标志含义 TBD）；`Unit=Pixel`。
- 颜色样本中 `0xFFFFFF`、`0x0` 不带 `FF` alpha；保持与样本一致（`0x` 十六进制），不要强行补 `FF`。

## 7. 图片引用结构

```xml
<File><ID>58</ID><Checked>true</Checked><Src>曲线背景图.BMP</Src></File>
```

- **所有图像引用结构（`[C-517]`）**：`Item Type="Image"` 的 `<File><ID>`、`LookAndFeel/Normal|Pressed/Image`、`PointerImage`、`BkImage`、`ImageOn`/`ImageOff` 等带 `Src` 的结构，其 `<ID>` 必须独立分配、从 `8193`（0x2001）起；**不要使用 `<Images>` 图片库 ID（0..N）或 <8192 的低 ID**。
  - `Item Type="Image"` 使用低 ID/库 ID → 编译报“没有有效的图像文件”；
  - `LookAndFeel/*/Image` 使用低 ID → 编译可能通过但图片不进入 `.ocmbin`，按钮图片/控件显示异常（首页按钮整体缺失的常见原因）；
  - `<Images><Image><ID>` 继续保持图片库 ID（0..N）；`ImageDyn.IDBase` 用图片库 ID，不适用 8193 规则。
- 空引用样本表现为 `<File />`（`Image` 样本中 297 个均为空）。
- 具体字段名按控件不同：`File`（Image）、`Image`（ImageSwipe/BkImage）、`PointerImage`（Pointer）、`ImageOn`/`ImageOff`（BitLamp）、`BkImage`/`BkImageActive`。

## 7a. 控件层级顺序（z-order）

- **`[C-520]`**：`<Items>` 顺序 = 层级；**先写的在上层（前景），后写的在下层（背景）**（OCM 与 VisualHMI 相反，禁止照搬“后写在上层”）。
- **`[C-521]` 从前景到背景的推荐层序**：
  `L0 浮层/弹窗` → `L1 交互/动态控件` → `L2 Text/Clock` → `L3 图标/装饰 Image` → `L4 Rect/RoundRect/Ellipse/Line` → `L5 全屏背景 Image（最后一项）`
- **`[C-522]`**：按层稳定排序，不按 ID 排序；背景必须写在控件/文字之后。
- **`[C-523]`**：全屏背景必须是最后一项；被 `Rect/RoundRect/Ellipse` 包含的控件不得排在该形状之前。
- 常见错误：`RoundRect 卡片背景 → CheckBtn → Text`（背景在最前会盖住按钮和文字）。正确：`CheckBtn → Text → RoundRect`。

## 7b. 参数控件不能由图片替代

- **硬约束 `[C-712]`**：`Input`、`SpinBtn`、`CheckBtn`、`BitButton`、`Slider`、`Progress`、`Timer1`、`InchingBtn`、`AssignBtn`、`KeyBtn`、`LinkBtn`、`MenuBtn`、`MenuItem` 等参数/交互控件必须使用真实控件并保留 `Reg`/`Value`/`Delta`/`Link` 等行为字段。
- 图片只能用作装饰、图标、背景或 `LookAndFeel` 的 `Normal`/`Pressed` 外观；不能生成一张带按钮/输入框的图片来代替真实控件。
- 静态 `Image`/`ImageDyn` 只适合展示图片素材；参数显示（数值/文本/进度/选择）必须用对应的真实控件。

## 8. 生成顺序建议

1. 从 `ocm-knowledge.json` 选 `model`；
2. 建 `<Settings>`；
3. 逐页写 `<Prop>` + `<Items>`；
4. 写 `<Regs>`（先登记所有控件引用到的地址与用户提供地址）；
5. 写 `<Images>`（若引用图片）；
6. 写 `<Keyboards>`/`<Menus>`（若引用）；
7. 按 `schema` 与 `[C-951]` 校验。
