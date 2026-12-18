# Progress · 进度条

> 家族：显示（f4-display） ｜ 状态：**verified** ｜ AI 可生成：**是**
> 先读 `03-constraints.md`（`[C-50x]`）与 `08-widgets-common.md`。

## 说明

按寄存器值显示百分比进度条。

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
| 8 | `Reg` | 寄存器 | `register-ref` | 是 | - | - |
| 9 | `Direction` | 方向 | `enum` | 否 | L2R / R2L / T2B / B2T | - |
| 10 | `FgMode` | 前景模式 | `number` | 否 | 1 | - |
| 11 | `FgColor` | 前景色 | `color` | 否 | 0xFF00FF00 | - |
| 12 | `BkMode` | 背景模式 | `number` | 否 | 0 | 样本 0/1；与文本 BkMode 枚举不同 |
| 13 | `BkColor` | 背景色 | `color` | 否 | - | - |
| 14 | `Text` | 文本 | `struct` | 否 | - | PercentMode,ShowPercent,Precision,Font,Color,Pos；可为空 |

## XML 字段顺序

```text
Locked,Name,ID,X,Y,Width,Height,Reg,Direction,FgMode,FgColor,BkMode,BkColor,Text
```

## 示例 XML

```xml
<Item Type="Progress">
  <Locked>false</Locked>
  <Name />
  <ID>632</ID>
  <X>673</X>
  <Y>398</Y>
  <Width>58</Width>
  <Height>24</Height>
  <Reg>65281</Reg>
  <Direction>L2R</Direction>
  <FgMode>1</FgMode>
  <FgColor>0xFF505050</FgColor>
  <BkMode>1</BkMode>
  <BkColor>0xFF343434</BkColor>
  <Text>
    <PercentMode>true</PercentMode>
    <ShowPercent>true</ShowPercent>
    <Precision>0</Precision>
    <Font>16</Font>
    <Color>0xFFFFFFFF</Color>
    <Pos>Center</Pos>
  </Text>
</Item>

<!-- 以上为真实样本（已去除无关缩进）；完整字段出现次数见样本工程 -->
```

## 关联

- 公共字段与外观：`08-widgets-common.md`
- 页面/寄存器：`07-screens.md`、`06-protocol.md`
- 字段元数据：`ocm-knowledge.json` → `templates.Progress`
