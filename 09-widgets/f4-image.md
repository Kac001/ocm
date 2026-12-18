# Image · 静态图片

> 家族：显示（f4-display） ｜ 状态：**verified** ｜ AI 可生成：**是**
> 先读 `03-constraints.md`（`[C-50x]`）与 `08-widgets-common.md`。

## 说明

显示一张静态图片；<File> 指向图像文件（Src）；File.ID 为独立引用 ID（建议≥8193），不得复用 <Images> 图片库 ID（C-517）。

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
| 8 | `File` | 图片 | `image-ref` | 否 | - | 结构：<ID>/<Checked>/<Src>；可为空 <File /> |

## XML 字段顺序

```text
Locked,Name,ID,X,Y,Width,Height,File
```

## 示例 XML

```xml
<Item Type="Image">
  <Locked>false</Locked>
  <Name />
  <ID>4135</ID>
  <X>362</X>
  <Y>413</Y>
  <Width>26</Width>
  <Height>36</Height>
  <File>
    <ID>10290</ID>
    <Checked>true</Checked>
    <Src>V.PNG</Src>
  </File>
</Item>

<!-- 以上为真实样本（已去除无关缩进）；完整字段出现次数见样本工程 -->
```

## 关联

- 公共字段与外观：`08-widgets-common.md`
- 页面/寄存器：`07-screens.md`、`06-protocol.md`
- 字段元数据：`ocm-knowledge.json` → `templates.Image`
