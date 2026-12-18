# 20 · 属性模板契约（Template Item Schema）

> 用途：让生成器/表单/Agent 用同一份元数据描述每个字段（名称、中文标签、控件类型、枚举、范围、默认值、是否必填、XML 路径）。
> 机器 Schema：`schema/template-item.schema.json`；字段数据：`ocm-knowledge.json` → `templates`。

## 1. 模板项字段（NAME/CAPTION/...）

| 键 | 类型 | 必填 | 含义 |
|---|---|---|---|
| `NAME` | string | ✅ | 字段唯一名，等于 XML 元素名或点分路径（如 `LookAndFeel.Normal.Text.Label`） |
| `CAPTION` | string | ✅ | 中文界面标签（用于属性栏/文档） |
| `CTYPE` | string | ✅ | 编辑控件类型（见下表） |
| `XML` | string | ✅ | XML 相对路径（如 `./X`、`./LookAndFeel/Normal/Text/Label`） |
| `VALUE` | any | — | 默认值/示例值 |
| `MIN` / `MAX` | number | — | 数值范围（仅 number/hex 类型） |
| `STEP` | number | — | 数值步进（仅 number） |
| `OPTIONS` | array<string> | — | 枚举可选项（仅 enum/bitflags） |
| `ENUMS` | array<{value,label}> | — | 枚举值→中文标签映射 |
| `REQUIRED` | bool | — | 是否必填；缺省为 `false` |
| `GROUP` | string | — | 属性分组（如 `控件参数`、`外观-正常`） |
| `DESC` | string | — | 说明/提示 |
| `UNIT` | string | — | 单位（如 `px`、`ms`、`%`） |
| `CONDITION` | string | — | 显示/必填条件（如 `BkMode=Color`） |
| `SINCE` | string | — | 支持版本或来源标注（如 `v35`、`TBD`） |
| `STATUS` | enum | — | `verified`（样本/历史实测）｜`schema`（仅逆向/schema）｜`tbd`（未验证） |

## 2. CTYPE（编辑控件类型）

| CTYPE | 含义 | 典型字段 |
|---|---|---|
| `text` | 单行文本 | `Name`、`Label` |
| `multiline` | 多行文本 | `Text`（含换行） |
| `number` | 整数/数值 | `X`、`Y`、`Width`、`Interval` |
| `decimal` | 小数 | `MinAngle`、`Step`（样本为多位小数字符串） |
| `bool` | 开关 | `Locked`、`Filled`、`Wrap` |
| `color` | ARGB 颜色 | `Color`、`BkColor`、`FgColor` |
| `hex` | 十六进制数 | `LCID`、`Mask`、`Code` |
| `enum` | 单选枚举 | `Align`、`BkMode`、`Direction` |
| `bitflags` | 位标志 | `Style`（字体样式，语义 TBD） |
| `image-ref` | 图片引用（选择 `Images` 条目） | `File`、`PointerImage`、`ImageOn`、`BkImage` |
| `register-ref` | 寄存器引用（选择 `Regs` 地址） | `Reg`、`RegPos`、`RegDistance` |
| `font-ref` | 字体选择（选择 `fonts.xml` ID） | `Font` |
| `page-ref` | 页面选择 | `Link.Target`（跳转目标，TBD 语义） |
| `menu-ref` | 菜单选择 | `Menu` |
| `keyboard-ref` | 键盘选择 | `Keyboard` |
| `struct` | 复合结构（子字段） | `Bk`、`LookAndFeel`、`Link`、`Ticks`、`Thumb`、`Channels` |
| `readonly` | 只读派生 | 由生成器计算的字段 |

> 该 CTYPE 表为本包定义（独立于任何具体实现）；若下游 UI 有自己的控件类型，可按上表映射。

## 3. 复合结构约定

| 结构 | 子字段（顺序） | 说明 |
|---|---|---|
| `Bk`（页面） | `Color`；`Image`（结构同图片引用，`[D-02]` 未验证） | 页面背景 |
| `LookAndFeel` | `Normal` → `Image`/`Text`；`Pressed` → 同上 | 按钮外观 |
| `…/Text` | `Label`、`Padding{Left,Top,Right,Bottom}`、`Effect` | `Effect`：属性 `Class=".solid"`，子 `Vertical`、`RightToLeft`、`Align`、`Font{Size,Style,Unit,Family}`、`Color` |
| `Link` | `Ctrl`、`Target`、`Data`（UserData） | LinkBtn 跳转 |
| `Channels` | `Channel*`：`id`、`Color`、`RegOffsetX`、`RegOffsetY`、`RegMultiplierX`、`RegMultiplierY` | 趋势图通道 |
| `Text`（Progress） | `PercentMode`、`ShowPercent`、`Precision`、`Font`、`Color`、`Pos` | 进度条文字 |
| `Thumb`（Slider） | `x`、`y`、`Width`、`Height`、`Image` | 滑块手柄（`[D-03]`） |
| `Ticks`（Slider） | `Type`、`Distance`、`Color`、`ShowNum`、`Font` | 刻度（`[D-03]`） |
| `Bk`（Slider） | `Mode`、`Color`、`Image` | 滑块背景（`[D-03]`） |

## 4. 模板项示例

```json
{
  "NAME": "X",
  "CAPTION": "X",
  "CTYPE": "number",
  "XML": "./X",
  "MIN": 0,
  "MAX": 1024,
  "REQUIRED": true,
  "GROUP": "控件参数",
  "UNIT": "px",
  "STATUS": "verified"
}
```

```json
{
  "NAME": "BkMode",
  "CAPTION": "背景模式",
  "CTYPE": "enum",
  "XML": "./BkMode",
  "OPTIONS": ["Trans", "Color", "Image"],
  "VALUE": "Trans",
  "ENUMS": [
    {"value": "Trans", "label": "透明"},
    {"value": "Color", "label": "纯色"},
    {"value": "Image", "label": "图像"}
  ],
  "REQUIRED": true,
  "GROUP": "文本",
  "STATUS": "verified"
}
```

## 4.1 对齐字段（Align）特别约定

- `Text`、`Input`、`Clock`、`KbInput`、`KbLimits`、`TextScrolling` 的 `Align` 为**必填**，不得为空。
- 按钮外观 `LookAndFeel/Normal|Pressed/Text/Effect/Align` 若该状态含 `Text`/`Effect`，必须写非空值（普通按钮 `Center`，菜单项 `MiddleLeft`）。
- 生成器/表单应在 UI 中默认选中：文本 `TopLeft`、输入 `TopCenter`、按钮 `Center`；不允许出现空白下拉。
- 机器校验应把空 `Align` 视为错误（见 `[C-515]`）。

## 5. 必填与条件规则

- 公共必填：`Locked`、`Name`、`ID`、`X`、`Y`、`Width`、`Height`（`Line` 例外；`Name` 可为空但元素需存在，`verify` 按样本）。
- 条件必填示例：
  - `BkMode=Color` → `BkColor` 必填；
  - `BkMode=Image` → `BkImage` 必填（结构见 `[D-02]`）；
  - `SrcType=Static` → `SrcStatic` 必填；`SrcType=Reg` → `SrcReg` 必填；`SrcType=Input` → `SrcInput` 必填。
- `STATUS` 为 `tbd` 的字段在生成时必须列入假设/未验证项（`[C-005]`）。

## 6. 机器校验

- `schema/template-item.schema.json` 定义一个模板项的 JSON Schema；
- `ocm-knowledge.json` 的 `templates.<Type>` 给出每类型字段数组（NAME/CAPTION/CTYPE/…）；
- 生成器必须先按 `[C-951]` 校验字段存在且类型合法。
