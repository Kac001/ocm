# TrendChart · 趋势图

> 家族：显示（f4-display） ｜ 状态：**verified** ｜ builder 可用：**是**
> 先读 `03-constraints.md`（`[C-50x]`）与 `08-widgets-common.md`。

## 说明

多通道趋势曲线；Channels 下每个 Channel 有 id/Color/RegOffsetX/Y/RegMultiplierX/Y。

相关差异/未验证项：[D-06]（见 `21-discrepancies.md`）。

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
| 8 | `Direction` | 方向 | `enum` | 否 | L2R / R2L / T2B / B2T | - |
| 9 | `SampleDepth` | 采样深度 | `number` | 否 | 16 | - |
| 10 | `SampleCount` | 采样点数 | `number` | 否 | 300 | - |
| 11 | `RegChannelSel` | 通道选择寄存器 | `register-ref` | 否 | -1 | - |
| 12 | `Channels` | 通道列表 | `struct` | 否 | - | Channels/Channel*: id,Color,RegOffsetX,RegOffsetY,RegMultiplierX,RegMultiplierY |

## XML 字段顺序

```text
Locked,Name,ID,X,Y,Width,Height,Direction,SampleDepth,SampleCount,RegChannelSel,Channels
```

## 示例 XML

```xml
<Item Type="TrendChart">
  <Locked>false</Locked>
  <Name />
  <ID>2427</ID>
  <X>203</X>
  <Y>63</Y>
  <Width>390</Width>
  <Height>220</Height>
  <Direction>L2R</Direction>
  <SampleDepth>16</SampleDepth>
  <SampleCount>300</SampleCount>
  <RegChannelSel>-1</RegChannelSel>
  <Channels>
    <Channel>
      <id>0</id>
      <Color>0xFFFF0000</Color>
      <RegOffsetX>-1</RegOffsetX>
      <RegOffsetY>-1</RegOffsetY>
      <RegMultiplierX>512</RegMultiplierX>
      <RegMultiplierY>513</RegMultiplierY>
    </Channel>
    <Channel>
      <id>1</id>
      <Color>0xFF0000FF</Color>
      <RegOffsetX>-1</RegOffsetX>
      <RegOffsetY>-1</RegOffsetY>
      <RegMultiplierX>514</RegMultiplierX>
      <RegMultiplierY>515</RegMultiplierY>
    </Channel>
    <Channel>
      <id>0</id>
      <Color>0xFFFF0000</Color>
      <RegOffsetX>-1</RegOffsetX>
      <RegOffsetY>-1</RegOffsetY>
      <RegMultiplierX>512</RegMultiplierX>
      <RegMultiplierY>513</RegMultiplierY>
    </Channel>
    <Channel>
      <id>1</id>
      <Color>0xFF0000FF</Color>
      <RegOffsetX>-1</RegOffsetX>
      <RegOffsetY>-1</RegOffsetY>
      <RegMultiplierX>514</RegMultiplierX>
      <RegMultiplierY>515</RegMultiplierY>
    </Channel>
    <Channel>
      <id>0</id>
      <Color>0xFFFF0000</Color>
      <RegOffsetX>-1</RegOffsetX>
      <RegOffsetY>-1</RegOffsetY>
      <RegMultiplierX>512</RegMultiplierX>
      <RegMultiplierY>513</RegMultiplierY>
    </Channel>
    <Channel>
      <id>1</id>
      <Color>0xFF0000FF</Color>
      <RegOffsetX>-1</RegOffsetX>
      <RegOffsetY>-1</RegOffsetY>
      <RegMultiplierX>514</RegMultiplierX>
      <RegMultiplierY>515</RegMultiplierY>
    </Channel>
    <Channel>
      <id>0</id>
      <Color>0xFFFF0000</Color>
      <RegOffsetX>-1</RegOffsetX>
      <RegOffsetY>-1</RegOffsetY>
      <RegMultiplierX>512</RegMultiplierX>
      <RegMultiplierY>513</RegMultiplierY>
    </Channel>
    <Channel>
      <id>1</id>
      <Color>0xFF0000FF</Color>
      <RegOffsetX>-1</RegOffsetX>
      <RegOffsetY>-1</RegOffsetY>
      <RegMultiplierX>514</RegMultiplierX>
      <RegMultiplierY>515</RegMultiplierY>
    </Channel>
  </Channels>
</Item>

<!-- 以上为真实样本（已去除无关缩进）；完整字段出现次数见样本工程 -->
```

## 注意

- 样本中 Channels 可出现多个 Channel，且存在重复 id 的通道（0/1 交替）；生成时按实际需求构建，注意多通道增删/校验尚未与 PC 完全对齐。

## 关联

- 公共字段与外观：`08-widgets-common.md`
- 页面/寄存器：`07-screens.md`、`06-protocol.md`
- 字段元数据：`ocm-knowledge.json` → `templates.TrendChart`
