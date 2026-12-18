# ImageDyn · 动态图片

> 家族：显示（f4-display） ｜ 状态：**verified** ｜ builder 可用：**是**
> 先读 `03-constraints.md`（`[C-50x]`）与 `08-widgets-common.md`。

## 说明

按寄存器值从 IDBase 起的连续图片 ID 中选择显示。

相关差异/未验证项：[D-06]（见 `21-discrepancies.md`）。

## 必填字段

`Locked`、`Name`、`ID`、`X`、`Y`、`Width`、`Height`、`Reg`、`IDBase`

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
| 9 | `IDBase` | 图像ID基址 | `number` | 是 | - | - |

## XML 字段顺序

```text
Locked,Name,ID,X,Y,Width,Height,Reg,IDBase
```

## 示例 XML

```xml
<Item Type="ImageDyn">
  <Locked>false</Locked>
  <Name />
  <ID>915</ID>
  <X>342</X>
  <Y>416</Y>
  <Width>16</Width>
  <Height>36</Height>
  <Reg>388</Reg>
  <IDBase>840</IDBase>
</Item>

<!-- 以上为真实样本（已去除无关缩进）；完整字段出现次数见样本工程 -->
```

## 关联

- 公共字段与外观：`08-widgets-common.md`
- 页面/寄存器：`07-screens.md`、`06-protocol.md`
- 字段元数据：`ocm-knowledge.json` → `templates.ImageDyn`
