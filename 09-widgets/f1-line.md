# Line · 线

> 家族：基础图形（f1-basic） ｜ 状态：**verified** ｜ builder 可用：**是**
> 先读 `03-constraints.md`（`[C-50x]`）与 `08-widgets-common.md`。

## 说明

两点直线（无 Name/Width/Height，字段顺序特殊）。

## 必填字段

`ID`、`Locked`、`X1`、`Y1`、`X2`、`Y2`

## 字段表（按 XML 顺序）

| # | 字段 | 中文 | 类型 | 必填 | 默认/枚举 | 说明 |
|---|---|---|---|---|---|---|
| 1 | `ID` | ID | `number` | 是 | - | - |
| 2 | `Locked` | 锁定 | `bool` | 是 | false | - |
| 3 | `X1` | X1 | `number` | 是 | - | - |
| 4 | `Y1` | Y1 | `number` | 是 | - | - |
| 5 | `X2` | X2 | `number` | 是 | - | - |
| 6 | `Y2` | Y2 | `number` | 是 | - | - |
| 7 | `Color` | 颜色 | `color` | 否 | 0xFF000000 | - |

## XML 字段顺序

```text
ID,Locked,X1,Y1,X2,Y2,Color
```

## 示例 XML

```xml
<Item Type="Line">
  <ID>499</ID>
  <Locked>false</Locked>
  <X1>393</X1>
  <Y1>550</Y1>
  <X2>393</X2>
  <Y2>550</Y2>
  <Color>0xFF000000</Color>
</Item>

<!-- 以上为真实样本（已去除无关缩进）；完整字段出现次数见样本工程 -->
```

## 关联

- 公共字段与外观：`08-widgets-common.md`
- 页面/寄存器：`07-screens.md`、`06-protocol.md`
- 字段元数据：`ocm-knowledge.json` → `templates.Line`
