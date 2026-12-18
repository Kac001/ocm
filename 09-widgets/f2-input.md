# Input · 输入/动态文本

> 家族：f2-input ｜ 状态：**verified** ｜ AI 可生成：**是**
> 先读 `03-constraints.md`（`[C-50x]`）与 `08-widgets-common.md`。

## 说明

绑定寄存器的动态显示/输入控件（样本中大量用于数值与字符串显示）。

> 参数/交互控件约束：必须使用本真实控件，不得用图片代替（`[C-712]`）。

## 必填字段

`Locked`、`Name`、`ID`、`X`、`Y`、`Width`、`Height`、`Reg`

## 字段表（按 XML 顺序）

| # | 字段 | 中文 | 类型 | 必填 | 默认/枚举 | 说明 |
|---|---|---|---|---|---|---|
| 1 | `Locked` | 锁定 | `bool` | 是 | false | - |
| 2 | `Name` | 名称 | `text` | 是 | - | - |
| 3 | `ID` | ID | `number` | 是 | - | - |
| 4 | `X` | X | `number` | 是 | - | - |
| 5 | `Y` | Y | `number` | 是 | - | - |
| 6 | `Width` | 宽度 | `number` | 是 | - | - |
| 7 | `Height` | 高度 | `number` | 是 | - | - |
| 8 | `Font` | 字体 | `font-ref` | 否 | 16 | - |
| 9 | `MarginH` | 水平边距 | `number` | 否 | 0 | - |
| 10 | `MarginV` | 垂直边距 | `number` | 否 | 0 | - |
| 11 | `LineGap` | 行间距 | `number` | 否 | 0 | - |
| 12 | `CharGap` | 字符间距 | `number` | 否 | 0 | - |
| 13 | `Align` | 对齐 | `enum` | 否 | TopLeft / TopCenter / TopRight / MiddleLeft / Center / MiddleRight / BottomLeft / BottomCenter / BottomRight | - |
| 14 | `BkMode` | 背景模式 | `enum` | 否 | Trans / Color / Image | - |
| 15 | `Color` | 颜色 | `color` | 否 | 0xFF000000 | - |
| 16 | `Text` | 文本 | `multiline` | 否 | - | - |
| 17 | `ColorActive` | 激活颜色 | `color` | 否 | 0xFFFFFFFF | - |
| 18 | `Reg` | 寄存器 | `register-ref` | 是 | - | - |
| 19 | `Keyboard` | 键盘 | `keyboard-ref` | 否 | 65534 | - |
| 20 | `Precision` | 小数位 | `number` | 否 | -1 | -1 表示按寄存器类型/整数显示 |
| 21 | `Password` | 密码 | `bool` | 否 | false | - |
| 22 | `KbAppendMode` | 追加输入 | `bool` | 否 | false | - |
| 23 | `BkColor` | 背景色 | `color` | 否 | - | 条件: BkMode=Color |
| 24 | `BkColorActive` | 激活背景色 | `color` | 否 | - | - |
| 25 | `BkImage` | 背景图像 | `image-ref` | 否 | - | - |

## XML 字段顺序

```text
Locked,Name,ID,X,Y,Width,Height,Font,MarginH,MarginV,LineGap,CharGap,Align,BkMode,Color,ColorActive,Reg,Keyboard,Precision,Password,KbAppendMode,BkColor,BkColorActive,BkImage
```

## 示例 XML

```xml
<Item Type="Input">
  <Locked>false</Locked>
  <Name />
  <ID>414</ID>
  <X>480</X>
  <Y>7</Y>
  <Width>51</Width>
  <Height>24</Height>
  <Font>16</Font>
  <MarginH>0</MarginH>
  <MarginV>0</MarginV>
  <LineGap>0</LineGap>
  <CharGap>0</CharGap>
  <Align>TopCenter</Align>
  <BkMode>Trans</BkMode>
  <Color>0xFF000000</Color>
  <ColorActive>0xFFFFFFFF</ColorActive>
  <Reg>9</Reg>
  <Keyboard>65534</Keyboard>
  <Precision>3</Precision>
  <Password>false</Password>
  <KbAppendMode>false</KbAppendMode>
</Item>

<!-- 以上为真实样本（已去除无关缩进）；完整字段出现次数见样本工程 -->
```

## 关联

- 公共字段与外观：`08-widgets-common.md`
- 页面/寄存器：`07-screens.md`、`06-protocol.md`
- 字段元数据：`ocm-knowledge.json` → `templates.Input`
