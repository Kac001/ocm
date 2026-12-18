# Clock · 时钟

> 家族：文本（f2-text） ｜ 状态：**verified** ｜ builder 可用：**是**
> 先读 `03-constraints.md`（`[C-50x]`）与 `08-widgets-common.md`。

## 说明

按模板显示日期/时间的文本（Text 使用 %yyyy/%MM/%dd 等占位符）。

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

## XML 字段顺序

```text
Locked,Name,ID,X,Y,Width,Height,Font,MarginH,MarginV,LineGap,CharGap,Align,BkMode,Color,Text
```

## 示例 XML

```xml
<Item Type="Clock">
  <Locked>false</Locked>
  <Name />
  <ID>377</ID>
  <X>4</X>
  <Y>7</Y>
  <Width>363</Width>
  <Height>24</Height>
  <Font>16</Font>
  <MarginH>0</MarginH>
  <MarginV>0</MarginV>
  <LineGap>0</LineGap>
  <CharGap>0</CharGap>
  <Align>TopLeft</Align>
  <BkMode>Trans</BkMode>
  <Color>0xFF000000</Color>
  <Text>%yyyy年%M月%d日,%dddd %HH:%mm:%ss</Text>
</Item>

<!-- 以上为真实样本（已去除无关缩进）；完整字段出现次数见样本工程 -->
```

## 关联

- 公共字段与外观：`08-widgets-common.md`
- 页面/寄存器：`07-screens.md`、`06-protocol.md`
- 字段元数据：`ocm-knowledge.json` → `templates.Clock`
