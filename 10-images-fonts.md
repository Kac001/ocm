# 10 · 图片、字体与资源

> 约束见 `03-constraints.md` 的 `[C-70x]`、`[C-71x]` 与 `04-generation-scope.md`。

## 1. 图片库（`images/` + `<Images>`）

### 1.1 目录

- 图片放在工程 `images/` 目录；
- 文件名可与 `Src` 一致（样本含中文名与大写扩展名，如 `曲线背景图.BMP`、`B0xxxx.PNG`）；
- 示例工程中的 `images/files.xml` 记录文件名与 MD5：

```xml
<Files>
  <File><Src>极性提示-zw.bmp</Src><Hash>491B667BA9A3C1A9005C6452E9EF2E6F</Hash></File>
</Files>
```

### 1.2 工程内图片条目

```xml
<Images>
  <Image>
    <ID>58</ID>
    <Checked>true</Checked>
    <Src>曲线背景图.BMP</Src>
    <Width>400</Width>
    <Height>260</Height>
  </Image>
</Images>
```

字段顺序 `[C-701]`；`ID` 唯一；`Src` 与磁盘文件逐字符/大小写一致（`[C-702]`）；`Width/Height` 与图片实际像素尺寸一致（`[C-703]`）。

> **注意 `[C-517]`**：`<Images><Image><ID>` 是图片库 ID（0..N）；但**所有带 `Src` 的图像引用结构**（`Item Type="Image"` 的 `<File>`、`LookAndFeel/*/Image`、`PointerImage`、`BkImage`、`ImageOn`/`ImageOff` 等）的 `<ID>` 都是独立引用 ID，必须从 `8193` 起分配，**不要写成图片库 ID 或 <8192 的低 ID**。
> - `Item Type="Image"` 用库 ID → 编译报“没有有效的图像文件”；
> - `LookAndFeel/*/Image` 用库 ID → 编译可能通过但图片不会进入 `.ocmbin`，按钮/控件不显示图片（首页按钮缺失的常见原因）。

### 1.3 引用方式

控件字段可能是：

| 控件 | 字段 |
|---|---|
| `Image` | `<File>…</File>` |
| `ImageDyn` | `IDBase`（以 ID 为基址的动态图组） |
| `BitLamp` | `ImageOn` / `ImageOff` |
| `Pointer` | `PointerImage` |
| 文本/输入/时钟 | `BkImage` / `BkImageActive` |
| `TextScrolling` | `BkImage`（schema 有；样本无） |
| 按钮外观 | `LookAndFeel/Normal/Image`、`Pressed/Image` |

引用结构：

```xml
<!-- 图片库条目：ID=58（示例） -->
<File><ID>8193</ID><Checked>true</Checked><Src>曲线背景图.BMP</Src></File>
```

> `File.ID` 是独立引用 ID（8193+），不等于图片库 ID。`LookAndFeel/*/Image` 同理。

- 可空写成 `<File />`；此时控件不显示图片。
- 生成器应在写 XML 前确认被引用的 `Src` 确实存在，并同步写入 `<Images>`（若缺失则报错或按 `[C-102]` 默认省略）。

### 1.4 图片约束（已验证/待验证）

- 格式：样本含 BMP、PNG；JPEG 由工程内 `JpegQuality/JpegMinLength` 相关（是否内嵌压缩 **TBD**）。
- 最大尺寸：由型号分辨率决定（`[C-202]`），超出屏幕不一定报错但会裁剪（TBD）。
- 动态图（`ImageDyn`/`ImageSwipe`/`BitFieldMultiStatusLamp`）：使用 `IDBase` 连续 ID 指向一组图片；具体偏移/匹配规则需按样本实测（`D-06`）。

### 1.5 图片生成策略（AI 必须执行）

默认生成的工程**必须有图片**（`[C-710]`）；只有用户明确要求“纯色/无图界面”时才允许 `images/` 为空。生成优先级见 `[C-711]`：

| 优先级 | 方式 | 适用 | 要点 |
|---|---|---|---|
| 1 | 用户提供图片 | 有素材 | 直接复制到 `images/`，按实际尺寸登记 |
| 2 | AI 图像生成 | 图标、插图、背景、卡片视觉 | 仅生成图形素材，**不要烘焙文字/数值/中文**；文字用 `Text`/`Input` 控件 |
| 3 | 程序化绘制 | 按钮态、面板、色块、进度底、简单图标 | 精确像素尺寸、颜色与主题一致、可复现；用内置绘图/Pillow/Canvas 直接写 PNG |
| 4 | 仓库 `assets/themes/` 素材 | 兜底 | 65 张 PNG（button/image/pointer/slider），见 `assets/themes/README.md` |

**AI 图像生成提示建议（可给图像模型）：**

```text
Flat UI icon for an industrial coffee machine touch screen, single centered object,
simple vector style, no text, no letters, no numbers, no watermark, consistent warm
brown/amber palette, transparent or solid #16110E background, square 1:1 composition,
clean edges, enough padding, 512x512.
```

**后处理与登记流程：**

1. 生成/绘制 → 裁剪/缩放为目标控件或图片尺寸（PNG/BMP）；
2. 文件名使用 ASCII 小写（如 `icon_bean_64.png`、`card_americano_228x152.png`）；
3. 复制到 `<project>/images/`；
4. 写入 `<Images><Image>`（`ID` 唯一、`Checked=true`、`Src` 大小写一致、`Width/Height`=实际像素）；
5. 如生成 `images/files.xml`，写入实际 MD5；
6. 在 `README_generated.md` 列出来源（用户提供 / AI 生成 / 程序化绘制 / 仓库主题素材）与用途（`[C-714]`）。

**示例：生成一个 64×64 咖啡豆图标并用于真实按钮（背景图仅作为外观）：**

```xml
<Images>
  <Image><ID>0</ID><Checked>true</Checked><Src>icon_bean_64.png</Src><Width>64</Width><Height>64</Height></Image>
</Images>
```

按钮仍然必须是真实 `CheckBtn`（带 `Reg`/`Value`），只把图标放到 `LookAndFeel/Normal/Image` 中；不得用 `Image` 控件冒充按钮（`[C-712]`）。

### 1.6 参数控件必须使用真实控件（禁止图片替代）

`[C-712]` 为硬约束：**涉及参数/交互的控件必须是真实控件**，不能只用图片代替。

| 场景 | 必须使用 | 禁止做法 |
|---|---|---|
| 数值/文本显示与输入 | `Input`（可配合 `SpinBtn`） | 用 `Image`/`ImageDyn`/`Text` 冒充可输入参数 |
| 增减/步进 | `SpinBtn`（`Reg`+`Delta`） | 用贴图按钮 + 无效点击区域 |
| 选项/开关 | `CheckBtn`、`BitButton` | 用 `Image` 冒充复选/位按钮 |
| 拖动/滑块 | `Slider`（`RegPos` 等；字段 TBD） | 用图片画滑块 |
| 进度/百分比 | `Progress`（`Reg`） | 用 `ImageDyn` 切换多张进度图 |
| 页面跳转/菜单 | `LinkBtn`、`MenuBtn`、`MenuItem` | 用 `Image` 当成按钮 |
| 定时动作 | `Timer1`（`Reg`） | 用动画图片替代 |
| 参数类按钮 | `AssignBtn`/`InchingBtn`/`KeyBtn` 等 | 用 `Image` 或 `Text` 冒充 |

允许的图片用途：页面装饰背景、面板/卡片底图、图标、插图、按钮 `LookAndFeel` 外观（`Normal`/`Pressed` 的 `Image`）、`Image`/`ImageDyn` 静态或动态展示（非参数输入替代）。判断标准：**该控件是否需要写寄存器/接收触摸输入/显示动态参数；是则必须是真实控件。**

## 2. 字体（`fonts/`）

### 2.1 `fonts.xml`

```xml
<Fonts>
  <Font>
    <Checked>false</Checked>
    <ID>0</ID>
    <Type>cp1252</Type>
    <Height>12</Height>
    <Name>ascii_8x12</Name>
    <SBCBpp>1</SBCBpp>
    <SBCWidth>8</SBCWidth>
    <SBCFile>ascii_8x12.bin</SBCFile>
  </Font>
  <Font>
    <Checked>false</Checked>
    <ID>1</ID>
    <Type>cp1252</Type>
    <Height>16</Height>
    <Name>ascii_8x16</Name>
    <SBCBpp>1</SBCBpp><SBCWidth>8</SBCWidth><SBCFile>ascii_8x16.bin</SBCFile>
    <MBCBpp>1</MBCBpp><MBCWidth>16</MBCWidth><MBCFile>gb2312_16x16.bin</MBCFile>
  </Font>
  ...
</Fonts>
```

- 完整 15 项字体表与可复制文件：**`assets/fonts/fonts.xml`**（配套 16 个 `.bin`）。
- 生成工程时必须把 `assets/fonts/fonts.xml` 与 `.bin` 复制到 `<project>/fonts/`（`[C-707]`）。
- 字段顺序 `[C-704]`；默认 `Checked=true` 的 ID 为 `15`（gbk_16x16）、`16`（gbk_24x24）、`17`（gbk_32x32）。
- 控件 `Font` 必须是 `fonts.xml` 中存在的 ID（`[C-705]`/`[C-708]`）；未指定时优先用 `15`/`16`/`17` 或 `11`。

| ID | Name | Type | Height | SBCFile | MBCFile |
|---|---|---|---|---|---|
| 0 | ascii_8x12 | cp1252 | 12 | ascii_8x12.bin | - |
| 1 | ascii_8x16 | cp1252 | 16 | ascii_8x16.bin | - |
| 2 | ascii_12x24 | cp1252 | 24 | ascii_12x24.bin | - |
| 3 | ascii_16x32 | cp1252 | 32 | ascii_16x32.bin | - |
| 4 | ascii_24x48 | cp1252 | 48 | ascii_24x48.bin | - |
| 5 | ascii_32x64 | cp1252 | 64 | ascii_32x64.bin | - |
| 6 | ascii_led_32x32 | cp1252 | 32 | ascii_led_32x32.bin | - |
| 10 | gb2312_16x16 | gb2312 | 16 | ascii_8x16.bin | gb2312_16x16.bin |
| 11 | gb2312_32x32 | gb2312 | 32 | ascii_16x32.bin | gb2312_32x32.bin |
| 12 | gb2312_48x48 | gb2312 | 48 | ascii_24x48.bin | gb2312_48x48.bin |
| 13 | gb2312_64x64 | gb2312 | 64 | ascii_32x64.bin | gb2312_64x64.bin |
| 14 | gbk_12x12 | gbk | 12 | ascii_8x12.bin | gbk_12x12.bin |
| 15 | gbk_16x16 | gbk | 16 | ascii_8x16.bin | gbk_16x16.bin |
| 16 | gbk_24x24 | gbk | 24 | ascii_12x24.bin | gbk_24x24.bin |
| 17 | gbk_32x32 | gbk | 32 | ascii_16x32.bin | gbk_32x32.bin |

### 2.2 字体文件

- 被控件引用的字体必须 `Checked=true`（`[C-518]`）；未勾选字体会被 builder 判为“没有指定字体或字体无效”。
- 每个 `<Font>` 的 `SBCFile`/`MBCFile` 指向 `fonts/` 下 `.bin` 文件；
- 不要引用不存在的文件；不要只写 `fonts.xml` 而不复制 `.bin`；
- 默认 `.bin` 全集在 `assets/fonts/`（16 个，其中 `gb2312_24x24.bin` 未在 `fonts.xml` 注册但原版保留），直接复制整套最稳妥。

## 3. 主题 / 键盘库 / 全局字体（套件资源）

- 套件 `themes/`、`fonts/`、`keyboards_pinyin/` 是全局资源；
- `keyboards_pinyin/keyboard_<W>x<H>/` 包含 `keyboard.ocmkbd` 及按键 PNG，可导入为键盘；
- 生成工程若不含键盘，`Input` 仍可引用系统预定义键盘 ID（`65534` 等，样本可见，语义 TBD）。

## 4. 生成检查

1. `Src` 文件存在且大小写一致，`Width/Height` 与实际像素一致；
2. `<Images>` 与 `<Image>` 结构完整、ID 唯一；默认至少有 1 张已登记图片（`[C-710]`）；
3. 参数/交互控件均为真实控件，未被 `Image`/`ImageDyn` 替代（`[C-712]`）；
4. 字体 ID 存在于 `fonts.xml`；
5. 字体文件与 `fonts.xml` 一致；
6. 不要复制与工程无关的图片（控制体积，但样本 T500 有 169 张仍可接受）。
