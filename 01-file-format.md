# 01 · 工程文件格式（`.ocmprj`）

> 先读 `03-constraints.md`（尤其 `[C-20x]`、`[C-50x]`）。本文件只讲“怎么写”，具体约束数值以 `03` 为准。

## 1. 容器

- 单文件 XML，路径固定为 `<工程目录>/project.ocmprj`。
- 编码 UTF-8（带不带 BOM 的原版工程都可读；生成时建议**不带 BOM**，首行声明 `encoding="UTF-8"`）。`[C-206]`
- 根元素：`<Project VerMinor="5" VerMajor="3" Target="<modelId>">`。`[C-204]`
- 换行与缩进仅为可读性；字段**顺序**有意义（原版按顺序读写），生成时按各文档给定顺序输出。

## 2. 顶层结构

```xml
<?xml version="1.0" encoding="UTF-8"?>
<Project VerMinor="5" VerMajor="3" Target="OCM800480T500-5D">
  <Settings>
    <Rotation>0</Rotation>
    <Name>OCM800480T500-5D</Name>
    <StartupPage>44</StartupPage>
    <JpegQuality>85</JpegQuality>
    <JpegMinLength>3000</JpegMinLength>
    <Grid>
      <Color>0xFF808080</Color>
      <Width>4</Width>
      <Height>4</Height>
    </Grid>
  </Settings>
  <Pages>
    <Page>
      <Prop> ... </Prop>
      <Items> ... </Items>
    </Page>
  </Pages>
  <Keyboards> ... </Keyboards>   <!-- 可选 -->
  <Menus> ... </Menus>           <!-- 可选 -->
  <Regs> ... </Regs>             <!-- 可选（通常存在） -->
  <Images> ... </Images>         <!-- 可选 -->
</Project>
```

顺序要求见 `[C-205]`。`Keyboards`、`Menus`、`Regs`、`Images` 的省略条件：样本中均出现但并非每个工程都有 `Keyboards`/`Menus`/`Images`（T500 无 `Menus`，金鹏无 `Keyboards` 之外差异）。**若控件/页引用了键盘/菜单/图片/寄存器，对应段必须存在**。

## 3. 值与类型规范

| 类型 | 写法 | 示例 | 约束 |
|---|---|---|---|
| 整数 | 十进制 | `<X>342</X>` / `<Interval>4000</Interval>` | `[C-407]` |
| 布尔 | 小写 | `<Locked>false</Locked>` | `[C-504]` |
| 颜色 | `0xAARRGGBB` | `<Color>0xFFBCEE11</Color>` | `[C-505]` |
| 枚举 | 固定字符串/数字 | `<Align>TopCenter</Align>` / `<FgMode>1</FgMode>` | 见各控件文档 |
| 十六进制 | `0x` 前缀 | `<LCID>0x804</LCID>` / `<Intensity>0x1</Intensity>` | 按字段文档 |
| 空值 | 自闭合 | `<Name />` | `[C-506]` |
| 多行文本 | 保留换行 | `警告！\r\n切换…` | XML 转义 |
| 用户数据 | 混合结构 | `<OnShow>...<Type>Bin</Type><Data>...</Data></OnShow>` | 见 `11` |

**不得**使用 `#RRGGBB`、`true/false` 大写、或把数值写成带单位的字符串（除非字段文档说明）。

## 4. 页面与集合

```xml
<Pages>
  <Page>
    <Prop>
      <ID>0</ID>
      <DefaultItem>-1</DefaultItem>
      <LCID>0x804</LCID>
      <Name>首页</Name>
      <Bk><Color>0xFFBCEE11</Color></Bk>
    </Prop>
    <Items>
      <Item Type="Rect">
        <Locked>false</Locked>
        <Name />
        <ID>872</ID>
        <X>0</X><Y>0</Y><Width>800</Width><Height>40</Height>
        <Filled>true</Filled>
        <Color>0xFF000000</Color>
      </Item>
    </Items>
  </Page>
</Pages>
```

页面 `Prop` 顺序见 `[C-402]`；`Items` 内每个 `<Item>` 的字段顺序见 `08-widgets-common.md` 与 `09-widgets/`。

**`Items` 的顺序是 z-order**：`[C-520]` 先写的在上层（前景），后写的在下层（背景）；背景/卡片放后面，全屏背景图放最后（`07-screens.md` §3.1）。

## 5. 集合段通用规则

- `<Regs><Reg>...</Reg>...</Regs>`：字段顺序 `[C-602]`。
- `<Images><Image>...</Image></Images>`：字段顺序 `[C-701]`。
- `<Keyboards><Keyboard><Prop>…</Prop><Items>…</Items></Keyboard></Keyboards>`：同 Page 结构（`Prop` 不含 `Bk`）。
- `<Menus><Menu><Prop>…</Prop><Items>…</Items></Menu></Menus>`：同 Keyboard，元素一般是 `MenuItem`。

## 6. 工程目录与必需资源

```text
<project>/
├── project.ocmprj          # 本文件
├── images/                 # 图片文件；可选 images/files.xml
├── config/
│   ├── initparams.xml      # 设备初始化参数（从 assets/config/ 复制）
│   └── sysregs.xml         # 系统寄存器（从 assets/config/ 复制）
├── fonts/                  # 从 assets/fonts/ 复制
│   ├── fonts.xml
│   └── *.bin               # 字体点阵
└── output/                 # 必须存在的空目录（原版编译写入 project.ocmbin）
```

目录与必需项见 `[C-801]`；`config`、`fonts`、`images` 的字段见 `05-project.md`、`10-images-fonts.md`。

## 7. 最小可用示例（单页 + 1 个矩形）

见 `05-project.md` 第 6 节；生成后请按 `[C-951]` 自检（型号、Type、ID、引用）。

## 8. 常见格式错误

| 错误 | 后果 | 修复 |
|---|---|---|
| 颜色写 `#RRGGBB` | 解析失败/颜色错 | 改 `0xFFRRGGBB` |
| `Src` 与磁盘文件大小写不一致 | 打开缺图 | 逐字符一致（Linux 大小写敏感） |
| 引用不存在的字体 ID | 显示异常/不被接受 | 用 `fonts.xml` 中已有 ID |
| `StartupPage` 指向不存在页 | 启动异常 | 改为有效页 ID 或 `-1` |
| 使用了 `Animation`/`Touch` | 本版不支持（`[D-01]`） | 改用 32 类之一 |
| 页面缺少 `<Bk>` 或 `<Items>` | 结构不完整 | 补全 |
