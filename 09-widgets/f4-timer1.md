# Timer1 · 定时器

> 家族：显示（f4-display） ｜ 状态：**verified** ｜ AI 可生成：**是**
> 先读 `03-constraints.md`（`[C-50x]`）与 `08-widgets-common.md`。

## 说明

周期定时修改寄存器值（Interval ms）。

> 参数/交互控件约束：必须使用本真实控件，不得用图片代替（`[C-712]`）。

## 必填字段

`Locked`、`Name`、`ID`、`X`、`Y`、`Width`、`Height`、`Reg`、`Interval`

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
| 9 | `Interval` | 间隔 | `number` | 是 | 1000 | - |
| 10 | `Loop` | 循环 | `number` | 否 | -1 | - |
| 11 | `Wrap` | 回绕 | `bool` | 否 | true | - |
| 12 | `Value` | 值 | `number` | 否 | +1 | 样本含 +1、1、-17 |
| 13 | `Disabled` | 禁用 | `bool` | 否 | false | - |

## XML 字段顺序

```text
Locked,Name,ID,X,Y,Width,Height,Reg,Interval,Loop,Wrap,Value,Disabled
```

## 示例 XML

```xml
<Item Type="Timer1">
  <Locked>false</Locked>
  <Name />
  <ID>2966</ID>
  <X>599</X>
  <Y>33</Y>
  <Width>35</Width>
  <Height>18</Height>
  <Reg>75</Reg>
  <Interval>4000</Interval>
  <Loop>-1</Loop>
  <Wrap>true</Wrap>
  <Value>+1</Value>
  <Disabled>false</Disabled>
</Item>

<!-- 以上为真实样本（已去除无关缩进）；完整字段出现次数见样本工程 -->
```

## 关联

- 公共字段与外观：`08-widgets-common.md`
- 页面/寄存器：`07-screens.md`、`06-protocol.md`
- 字段元数据：`ocm-knowledge.json` → `templates.Timer1`
