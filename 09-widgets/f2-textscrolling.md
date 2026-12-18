# TextScrolling · 滚动文本

> 家族：文本（f2-text） ｜ 状态：**tbd** ｜ builder 可用：**是**
> 先读 `03-constraints.md`（`[C-50x]`）与 `08-widgets-common.md`。

## 说明

滚动显示的文本；样本未出现，字段来自 pcl Tag / schema。

相关差异/未验证项：[D-15]（见 `21-discrepancies.md`）。

## 必填字段

`Locked`、`Name`、`ID`、`X`、`Y`、`Width`、`Height`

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
| 17 | `ColorActive` | 激活颜色 | `color` | 否 | - | - |
| 18 | `Direction` | 方向 | `enum` | 否 | L2R / R2L / T2B / B2T | - |
| 19 | `Interval` | 间隔 | `number` | 否 | - | - |
| 20 | `RegDistance` | 滚动距离寄存器 | `register-ref` | 否 | - | - |
| 21 | `RegText` | 滚动文本寄存器 | `register-ref` | 否 | - | - |
| 22 | `BkColorActive` | 激活背景色 | `color` | 否 | - | - |

## XML 字段顺序

```text
TBD（pcl Tag: Align,BkColor,BkColorActive,BkImage,BkImageActive,BkMode,CharGap,Color,ColorActive,Direction,Font,Interval,LineGap,MarginH,MarginV,RegDistance,RegText,Text）
```

## 示例 XML

```xml
<Item Type="TextScrolling">
  <Locked>False</Locked>
  <Name></Name>
  <ID>0</ID>
  <X>0</X>
  <Y>0</Y>
  <Width>0</Width>
  <Height>0</Height>
  <Font>16</Font>
  <MarginH>0</MarginH>
  <MarginV>0</MarginV>
  <LineGap>0</LineGap>
  <CharGap>0</CharGap>
  <Align>TopLeft</Align>
  <BkMode>Trans</BkMode>
  <Color>0xFF000000</Color>
  <Text></Text>
  <ColorActive>0xFF000000</ColorActive>
  <Direction>L2R</Direction>
  <Interval>0</Interval>
  <RegDistance></RegDistance>
  <RegText></RegText>
  <BkColorActive>0xFF000000</BkColorActive>
</Item>

<!-- 该示例为按字段表生成的骨架，不是真实样本；字段/顺序需按 [D-07] 实测验证 -->
```

## 关联

- 公共字段与外观：`08-widgets-common.md`
- 页面/寄存器：`07-screens.md`、`06-protocol.md`
- 字段元数据：`ocm-knowledge.json` → `templates.TextScrolling`
