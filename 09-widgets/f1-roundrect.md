# RoundRect · 圆角矩形

> 家族：基础图形（f1-basic） ｜ 状态：**verified** ｜ builder 可用：**是**
> 先读 `03-constraints.md`（`[C-50x]`）与 `08-widgets-common.md`。

## 说明

带圆角的矩形。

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
| 8 | `Filled` | 填充 | `bool` | 否 | true | - |
| 9 | `Color` | 颜色 | `color` | 否 | 0xFF000000 | - |
| 10 | `Radius` | 圆角 | `number` | 否 | 5 | - |

## XML 字段顺序

```text
Locked,Name,ID,X,Y,Width,Height,Filled,Color,Radius
```

## 示例 XML

```xml
<Item Type="RoundRect">
  <Locked>false</Locked>
  <Name />
  <ID>454</ID>
  <X>712</X>
  <Y>3</Y>
  <Width>60</Width>
  <Height>30</Height>
  <Filled>false</Filled>
  <Color>0xFF000000</Color>
  <Radius>5</Radius>
</Item>

<!-- 以上为真实样本（已去除无关缩进）；完整字段出现次数见样本工程 -->
```

## 关联

- 公共字段与外观：`08-widgets-common.md`
- 页面/寄存器：`07-screens.md`、`06-protocol.md`
- 字段元数据：`ocm-knowledge.json` → `templates.RoundRect`
