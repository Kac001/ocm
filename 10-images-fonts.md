# 10 · 图片、字体与资源

> 约束见 `03-constraints.md` 的 `[C-70x]`。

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
<File><ID>58</ID><Checked>true</Checked><Src>曲线背景图.BMP</Src></File>
```

- 可空写成 `<File />`；此时控件不显示图片。
- 生成器应在写 XML 前确认被引用的 `Src` 确实存在，并同步写入 `<Images>`（若缺失则报错或按 `[C-102]` 默认省略）。

### 1.4 图片约束（已验证/待验证）

- 格式：样本含 BMP、PNG；JPEG 由工程内 `JpegQuality/JpegMinLength` 相关（是否内嵌压缩 **TBD**）。
- 最大尺寸：由型号分辨率决定（`[C-202]`），超出屏幕不一定报错但会裁剪（TBD）。
- 动态图（`ImageDyn`/`ImageSwipe`/`BitFieldMultiStatusLamp`）：使用 `IDBase` 连续 ID 指向一组图片；具体偏移/匹配规则需按样本实测（`D-06`）。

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

- 每个 `<Font>` 的 `SBCFile`/`MBCFile` 指向 `fonts/` 下 `.bin` 文件；
- 不要引用不存在的文件；不要只写 `fonts.xml` 而不复制 `.bin`；
- 默认 `.bin` 全集在 `assets/fonts/`（16 个，其中 `gb2312_24x24.bin` 未在 `fonts.xml` 注册但原版保留），直接复制整套最稳妥。

## 3. 主题 / 键盘库 / 全局字体（套件资源）

- 套件 `themes/`、`fonts/`、`keyboards_pinyin/` 是全局资源；
- `keyboards_pinyin/keyboard_<W>x<H>/` 包含 `keyboard.ocmkbd` 及按键 PNG，可导入为键盘；
- 生成工程若不含键盘，`Input` 仍可引用系统预定义键盘 ID（`65534` 等，样本可见，语义 TBD）。

## 4. 生成检查

1. `Src` 文件存在且大小写一致；
2. `<Images>` 与 `<Image>` 结构完整、ID 唯一；
3. 字体 ID 存在于 `fonts.xml`；
4. 字体文件与 `fonts.xml` 一致；
5. 不要复制与工程无关的图片（控制体积，但样本 T500 有 169 张仍可接受）。
