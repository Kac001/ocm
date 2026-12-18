# Pointer · 指针/仪表

> 家族：显示（f4-display） ｜ 状态：**verified** ｜ builder 可用：**是**
> 先读 `03-constraints.md`（`[C-50x]`）与 `08-widgets-common.md`。

## 说明

按寄存器值旋转指针图片（仪表盘）。

## 必填字段

`Locked`、`Name`、`ID`、`X`、`Y`、`Width`、`Height`、`Reg`、`PointerWidth`、`PointerHeight`、`PointerLocationX`、`PointerLocationY`、`PointerRotationX`、`PointerRotationY`、`Step`、`MinAngle`、`MaxAngle`、`PointerImage`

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
| 9 | `PointerWidth` | 指针宽度 | `number` | 是 | - | - |
| 10 | `PointerHeight` | 指针高度 | `number` | 是 | - | - |
| 11 | `PointerLocationX` | 指针位置X | `number` | 是 | - | - |
| 12 | `PointerLocationY` | 指针位置Y | `number` | 是 | - | - |
| 13 | `PointerRotationX` | 旋转中心X | `number` | 是 | - | - |
| 14 | `PointerRotationY` | 旋转中心Y | `number` | 是 | - | - |
| 15 | `Step` | 步进 | `decimal` | 是 | - | - |
| 16 | `MinAngle` | 最小角度 | `decimal` | 是 | - | - |
| 17 | `MaxAngle` | 最大角度 | `decimal` | 是 | - | - |
| 18 | `PointerImage` | 指针图像 | `image-ref` | 是 | - | - |

## XML 字段顺序

```text
Locked,Name,ID,X,Y,Width,Height,Reg,PointerWidth,PointerHeight,PointerLocationX,PointerLocationY,PointerRotationX,PointerRotationY,Step,MinAngle,MaxAngle,PointerImage
```

## 示例 XML

```xml
<Item Type="Pointer">
  <Locked>false</Locked>
  <Name />
  <ID>985</ID>
  <X>168</X>
  <Y>62</Y>
  <Width>465</Width>
  <Height>360</Height>
  <Reg>153</Reg>
  <PointerWidth>92</PointerWidth>
  <PointerHeight>9</PointerHeight>
  <PointerLocationX>233</PointerLocationX>
  <PointerLocationY>306</PointerLocationY>
  <PointerRotationX>291</PointerRotationX>
  <PointerRotationY>3</PointerRotationY>
  <Step>1.000000000000000000000000</Step>
  <MinAngle>45.000000000000000000000000</MinAngle>
  <MaxAngle>135.000000000000000000000000</MaxAngle>
  <PointerImage>
    <ID>8927</ID>
    <Checked>true</Checked>
    <Src>仪表盘设-指针计1.PNG</Src>
  </PointerImage>
</Item>

<!-- 以上为真实样本（已去除无关缩进）；完整字段出现次数见样本工程 -->
```

## 关联

- 公共字段与外观：`08-widgets-common.md`
- 页面/寄存器：`07-screens.md`、`06-protocol.md`
- 字段元数据：`ocm-knowledge.json` → `templates.Pointer`
