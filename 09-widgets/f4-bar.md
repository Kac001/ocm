# Bar · 条形图

> 家族：显示（f4-display） ｜ 状态：**tbd** ｜ builder 可用：**是**
> 先读 `03-constraints.md`（`[C-50x]`）与 `08-widgets-common.md`。

## 说明

条形/填充条显示（样本未出现；字段来自 pcl/schema）。

相关差异/未验证项：[D-07]（见 `21-discrepancies.md`）。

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
| 8 | `RegFillColor` | 填充颜色寄存器 | `register-ref` | 否 | - | - |
| 9 | `RegFillPos1` | 填充起点寄存器 | `register-ref` | 否 | - | - |
| 10 | `RegFillPos2` | 填充终点寄存器 | `register-ref` | 否 | - | - |
| 11 | `BkColor` | 背景色 | `color` | 否 | - | - |
| 12 | `BkMode` | 背景模式 | `enum` | 否 | Trans / Color / Image | - |
| 13 | `FillColor` | 填充颜色 | `color` | 否 | - | - |
| 14 | `FillPos1` | 填充起点 | `text` | 否 | - | - |
| 15 | `FillPos2` | 填充终点 | `text` | 否 | - | - |
| 16 | `Horz` | 水平 | `bool` | 否 | - | - |

## XML 字段顺序

```text
Locked,Name,ID,X,Y,Width,Height,RegFillColor,RegFillPos1,RegFillPos2,BkColor,BkMode,FillColor,FillPos1,FillPos2,Horz

# 未验证：以上顺序按字段表推导（非样本实测），见 [D-07]
```

## 示例 XML

```xml
<Item Type="Bar">
  <Locked>False</Locked>
  <Name></Name>
  <ID>0</ID>
  <X>0</X>
  <Y>0</Y>
  <Width>0</Width>
  <Height>0</Height>
  <RegFillColor></RegFillColor>
  <RegFillPos1></RegFillPos1>
  <RegFillPos2></RegFillPos2>
  <BkColor>0xFF000000</BkColor>
  <BkMode>Trans</BkMode>
  <FillColor>0xFF000000</FillColor>
  <FillPos1></FillPos1>
  <FillPos2></FillPos2>
  <Horz>false</Horz>
</Item>

<!-- 该示例为按字段表生成的骨架，不是真实样本；字段/顺序需按 [D-07] 实测验证 -->
```

## 注意

- pcl Tag: BkColor,BkMode,Horz,RegFillColor,RegFillPos1,RegFillPos2；Web schema 还含 FillColor/FillPos1/FillPos2。

## 关联

- 公共字段与外观：`08-widgets-common.md`
- 页面/寄存器：`07-screens.md`、`06-protocol.md`
- 字段元数据：`ocm-knowledge.json` → `templates.Bar`
