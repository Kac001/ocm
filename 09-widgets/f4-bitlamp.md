# BitLamp · 位指示灯

> 家族：显示（f4-display） ｜ 状态：**tbd** ｜ builder 可用：**是**
> 先读 `03-constraints.md`（`[C-50x]`）与 `08-widgets-common.md`。

## 说明

按寄存器位显示亮/灭图片（样本未出现）。

相关差异/未验证项：[D-07]（见 `21-discrepancies.md`）。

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
| 9 | `AllBits` | 全部位 | `bool` | 否 | - | - |
| 10 | `BitMask` | 位掩码 | `hex` | 否 | - | - |
| 11 | `ImageOn` | 亮图 | `image-ref` | 否 | - | - |
| 12 | `ImageOff` | 灭图 | `image-ref` | 否 | - | - |

## XML 字段顺序

```text
Locked,Name,ID,X,Y,Width,Height,Reg,AllBits,BitMask,ImageOn,ImageOff

# 未验证：以上顺序按字段表推导（非样本实测），见 [D-07]
```

## 示例 XML

```xml
<Item Type="BitLamp">
  <Locked>False</Locked>
  <Name></Name>
  <ID>0</ID>
  <X>0</X>
  <Y>0</Y>
  <Width>0</Width>
  <Height>0</Height>
  <Reg></Reg>
  <AllBits>false</AllBits>
  <BitMask>0x0</BitMask>
</Item>

<!-- 该示例为按字段表生成的骨架，不是真实样本；字段/顺序需按 [D-07] 实测验证 -->
```

## 注意

- pcl Tag: AllBits,BitMask,ImageOff,ImageOn,Reg。

## 关联

- 公共字段与外观：`08-widgets-common.md`
- 页面/寄存器：`07-screens.md`、`06-protocol.md`
- 字段元数据：`ocm-knowledge.json` → `templates.BitLamp`
