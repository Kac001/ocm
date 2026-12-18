# Slider · 滑块

> 家族：显示（f4-display） ｜ 状态：**tbd** ｜ AI 可生成：**是**
> 先读 `03-constraints.md`（`[C-50x]`）与 `08-widgets-common.md`。

## 说明

滑块拖动写寄存器（样本未出现；结构来自 pcl/schema）。

> 参数/交互控件约束：必须使用本真实控件，不得用图片代替（`[C-712]`）。

相关差异/未验证项：[D-03]、[D-07]（见 `21-discrepancies.md`）。

## 必填字段

`Locked`、`Name`、`ID`、`X`、`Y`、`Width`、`Height`、`RegPos`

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
| 8 | `RegPos` | 位置寄存器 | `register-ref` | 是 | - | - |
| 9 | `Steps` | 步数 | `number` | 否 | - | - |
| 10 | `Horz` | 水平 | `bool` | 否 | - | - |
| 11 | `Touch` | 触摸 | `enum` | 否 | thumb / disabled | - |
| 12 | `Notification` | 通知 | `enum` | 否 | dragmove / dragover / thumb / disabled | - |
| 13 | `Bk` | 背景 | `struct` | 否 | - | Mode(1|2),Color,Image |
| 14 | `Thumb` | 滑块 | `struct` | 否 | - | x,y,Width,Height,Image |
| 15 | `Ticks` | 刻度 | `struct` | 否 | - | Type(direction|rb|both|disabled),Distance,Color,ShowNum,Font |

## XML 字段顺序

```text
Locked,Name,ID,X,Y,Width,Height,RegPos,Steps,Horz,Touch,Notification,Bk,Thumb,Ticks

# 未验证：以上顺序按字段表推导（非样本实测），见 [D-07]
```

## 示例 XML

```xml
<Item Type="Slider">
  <Locked>False</Locked>
  <Name></Name>
  <ID>0</ID>
  <X>0</X>
  <Y>0</Y>
  <Width>0</Width>
  <Height>0</Height>
  <RegPos></RegPos>
  <Steps>0</Steps>
  <Horz>false</Horz>
  <Touch>thumb</Touch>
  <Notification>dragmove</Notification>
</Item>

<!-- 该示例为按字段表生成的骨架，不是真实样本；字段/顺序需按 [D-07] 实测验证 -->
```

## 关联

- 公共字段与外观：`08-widgets-common.md`
- 页面/寄存器：`07-screens.md`、`06-protocol.md`
- 字段元数据：`ocm-knowledge.json` → `templates.Slider`
