# 05 · 工程、Settings 与设备型号

> 先读 `03-constraints.md`（`[C-20x]`、`[C-30x]`）。型号列表见 `ocm-knowledge.json` 的 `models`。

## 1. 工程目录

```text
<project>/
├── project.ocmprj
├── images/                 # 可选图片 + files.xml
├── config/initparams.xml   # 设备参数（从 assets/config/ 复制）
├── config/sysregs.xml      # 系统寄存器（从 assets/config/ 复制）
├── fonts/fonts.xml + *.bin # 字库（必须，从 assets/fonts/ 复制）
└── output/                 # 必须存在的空目录（原版编译写入 project.ocmbin）
```

见 `[C-801]`。

## 2. `<Settings>`

| 字段 | 类型 | 示例 | 说明 | 约束 |
|---|---|---|---|---|
| `Rotation` | int | `0` | 屏幕旋转 | `[C-302]`（仅 0 已验证） |
| `Name` | string | `OCM800480T500-5D` | 工程/型号名 | 样本与型号一致 |
| `StartupPage` | int | `44` / `-1` | 启动页 ID；`-1` 样本存在 | `[C-303]` |
| `JpegQuality` | int | `85` / `100` | JPEG 压缩质量 | `[C-304]`（范围 TBD） |
| `JpegMinLength` | int | `3000` / `0` | JPEG 最小长度阈值 | `[C-304]`（TBD） |
| `Grid/Color` | color | `0xFF808080` | 网格颜色 | `[C-305]` |
| `Grid/Width` | int | `4` | 网格宽 | `[C-305]` |
| `Grid/Height` | int | `4` | 网格高 | `[C-305]` |

## 3. 设备型号

### 3.1 型号来源
`<套件>/models/2d.xml`、`3d.xml`、`4d.xml`、`5d.xml`，共 **57** 个型号：
- `-2D` 12 个，`-3D` 15 个，`-4D` 15 个，`-5D` 15 个；
- 每个型号定义 `ID`、`Series`、`PixelFormat`（`16bppRGB565`）、`HorzRes`、`VertRes`，以及套件内各模块配置名（仅作型号元数据，不代表生成时运行它们）。

生成前读取：`modelId → {w, h, series}`。**不得**凭空写型号或分辨率（`[C-201]`/`[C-202]`）。

常见型号（完整列表见 `ocm-knowledge.json`）：

| Model ID | 分辨率 | 系列 |
|---|---|---|
| `OCM320240T350-5D` | 320×240 | 5D |
| `OCM480272T430-5D` | 480×272 | 5D |
| `OCM480480T400-5D` | 480×480 | 5D |
| `OCM800480T500-5D` | 800×480 | 5D |
| `OCM800600T800-5D` | 800×600 | 5D |
| `OCM1024600T101-5D` | 1024×600 | 5D |

### 3.2 换型号（转换设备）
- 禁止仅修改 `Target`（`[C-203]`）。
- 正确流程：读取旧型号宽高 → 计算缩放/重排策略 → 更新 `Target` → 调整每页/每控件坐标与尺寸 → 更新图片尺寸引用 → 按 `schema` 自检。
- 对超出新屏幕的控件：完全超出属错误，部分超出属警告（`[C-510]`）；新生成工程应避免越界。

## 4. 设备配置 `config/initparams.xml`

样本结构（`<Doc Schema="44">`）：

```xml
<Doc Schema="44">
  <Power><StandbyTime>0</StandbyTime></Power>
  <Screen>
    <Rotation>None</Rotation>
    <UpdateInterval>200</UpdateInterval>
    <NormalBrightness>122</NormalBrightness>
    <StandbyBrightness>5</StandbyBrightness>
  </Screen>
  <Touch><TouchEnable>true</TouchEnable><TouchNotify>Disabled</TouchNotify></Touch>
  <Sound><SoundEnable>true</SoundEnable><SoundAlert>HitControl</SoundAlert></Sound>
  <Comm>
    <Baudrate>57600</Baudrate>
    <CmdCRC>false</CmdCRC>
    <CmdACK>false</CmdACK>
    <CmdHdr>A55A</CmdHdr>
    <CmdVarLE>false</CmdVarLE>
  </Comm>
  <CurveBuf>
    <buf0>780</buf0> ... <buf7>476</buf7>
  </CurveBuf>
</Doc>
```

- 枚举取值：`Rotation=None`（其他值 TBD）、`TouchNotify=Disabled`、`SoundAlert=HitControl`（其他值 TBD）。
- 默认配置模板在仓库 `assets/config/`（`initparams.xml` + `sysregs.xml`，来自 T500-5D 样本）：生成时必须直接复制到 `<project>/config/`（`[C-807]`），不得自行编造 `CurveBuf` 或系统寄存器。
- `Comm` 字段直接决定 `06-protocol.md` 的指令帧是否带 CRC/ACK 及字节序。

## 5. 系统寄存器 `config/sysregs.xml`

```xml
<Doc>
  <Regs>
    <Reg><Addr>65280</Addr><Writable>true</Writable><Notify>false</Notify></Reg>
    ...
  </Regs>
</Doc>
```

- 样本为 `0xFF00–0xFF19` 的系统寄存器（`65280+`）。
- 控件 `Reg` 可引用系统寄存器（例如样本中按钮/进度条引用 `65281`）。
- 工程 `<Regs>` 与 `sysregs.xml` 的地址空间关系需按真实工程确认；自定义寄存器建议避开 `0xFF00+`（`[C-607]`，TBD）。

## 6. 最小可用工程（示例）

```xml
<?xml version="1.0" encoding="UTF-8"?>
<Project VerMinor="5" VerMajor="3" Target="OCM800480T500-5D">
  <Settings>
    <Rotation>0</Rotation>
    <Name>OCM800480T500-5D</Name>
    <StartupPage>0</StartupPage>
    <JpegQuality>85</JpegQuality>
    <JpegMinLength>3000</JpegMinLength>
    <Grid><Color>0xFF808080</Color><Width>4</Width><Height>4</Height></Grid>
  </Settings>
  <Pages>
    <Page>
      <Prop>
        <ID>0</ID><DefaultItem>-1</DefaultItem><LCID>0x804</LCID><Name>主页面</Name>
        <Bk><Color>0xFF000000</Color></Bk>
      </Prop>
      <Items>
        <!-- z-order: 先写前景，后写背景（[C-520]~[C-523]） -->
        <Item Type="Text">
          <Locked>false</Locked><Name /><ID>101</ID>
          <X>16</X><Y>60</Y><Width>400</Width><Height>32</Height>
          <Font>16</Font><MarginH>0</MarginH><MarginV>0</MarginV><LineGap>0</LineGap><CharGap>0</CharGap>
          <Align>TopLeft</Align><BkMode>Trans</BkMode><Color>0xFFFFFFFF</Color><Text>Hello</Text>
        </Item>
        <Item Type="Image">
          <Locked>false</Locked><Name /><ID>102</ID>
          <X>16</X><Y>104</Y><Width>32</Width><Height>32</Height>
          <File><ID>8193</ID><Checked>true</Checked><Src>icon.png</Src></File>
        </Item>
        <Item Type="Rect">
          <Locked>false</Locked><Name /><ID>100</ID>
          <X>0</X><Y>0</Y><Width>800</Width><Height>48</Height>
          <Filled>true</Filled><Color>0xFF202020</Color>
        </Item>
      </Items>
    </Page>
  </Pages>
  <Regs>
    <Reg>
      <Addr>100</Addr><Name /><Comment /><Readable>true</Readable><Writable>true</Writable>
      <Notify>false</Notify><Type>U16</Type><Min>0</Min><Max>65535</Max><Ini>0</Ini>
    </Reg>
  </Regs>
  <Images>
    <Image><ID>0</ID><Checked>true</Checked><Src>icon.png</Src><Width>32</Width><Height>32</Height></Image>
  </Images>
</Project>
```

> 注意：`Image` 的 `File.ID=8193` 是独立引用 ID，`<Images>` 条目 ID=0 是图片库 ID（`[C-517]`）。该示例按 z-order 前景在前、背景在后排列：`Text` → `Image` → `Rect`（背景 `Rect` 最后）。交付前必须按 [C-801] 从 `assets/config/` 复制 `config/`、从 `assets/fonts/` 复制 `fonts/`（含 `fonts.xml` 与全部 `.bin`），生成 `images/icon.png` 并登记到 `<Images>`，保留空目录 `output/`。AI 只写文件/生成素材，不运行目标软件；是否与原版兼容由用户侧验证。
