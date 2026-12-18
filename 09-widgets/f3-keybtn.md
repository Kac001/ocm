# KeyBtn · 键码按钮

> 家族：按钮（f3-button） ｜ 状态：**verified** ｜ AI 可生成：**是**
> 先读 `03-constraints.md`（`[C-50x]`）与 `08-widgets-common.md`。

## 说明

发送键码（主要用于键盘）。

> 参数/交互控件约束：必须使用本真实控件，不得用图片代替（`[C-712]`）。

> 对齐约束：`LookAndFeel/Normal|Pressed/Text/Effect/Align` 若存在 Text/Effect，必须写非空值（普通按钮 `Center`，菜单项 `MiddleLeft`；`[C-515]`）。
>
> **可见性约束（`[C-524]`）**： `LookAndFeel/*/Text` 只有在同一状态存在 `LookAndFeel/*/Image` 时才会在演示/设备模式显示；无图像皮肤的纯文本 LookAndFeel 在编辑模式可见、演示模式会消失。请改用独立 `Text` 控件（位图字体 15/16/17）叠加，或为 Normal+Pressed 提供图片皮肤。

## 必填字段

`Locked`、`Name`、`ID`、`X`、`Y`、`Width`、`Height`、`Code`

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
| 8 | `Code` | 键码 | `hex` | 是 | 0x1B | - |
| 9 | `LookAndFeel` | 外观 | `struct` | 否 | - | 可选；可为空 <LookAndFeel />；含 Normal/Pressed → Image(image-ref) + Text{Label,Padding{Left,Top,Right,Bottom},Effect(Class=".solid"){Vertical,RightToLeft,Align(必填非空),Font{Size,Style,Unit,Family},Color}}；按钮标签 Align=Center，菜单项 MiddleLeft |

## XML 字段顺序

```text
Locked,Name,ID,X,Y,Width,Height,Code,LookAndFeel
```

## 示例 XML

```xml
<Item Type="KeyBtn">
  <Locked>false</Locked>
  <Name />
  <ID>60070</ID>
  <X>687</X>
  <Y>51</Y>
  <Width>72</Width>
  <Height>35</Height>
  <Code>0x1B</Code>
  <LookAndFeel>
    <Normal>
      <Image>
        <ID>8397</ID>
        <Checked>true</Checked>
        <Src>红色色按钮.BMP</Src>
      </Image>
      <Text>
        <Label>X</Label>
        <Padding>
          <Left>0</Left>
          <Top>0</Top>
          <Right>0</Right>
          <Bottom>0</Bottom>
        </Padding>
        <Effect Class=".solid">
          <Vertical>false</Vertical>
          <RightToLeft>false</RightToLeft>
          <Align>Center</Align>
          <Font>
            <Size>26</Size>
            <Style>1</Style>
            <Unit>Pixel</Unit>
            <Family>SimSun-ExtB</Family>
          </Font>
          <Color>0xFFFFFF</Color>
        </Effect>
      </Text>
    </Normal>
    <Pressed>
      <Image>
        <ID>8398</ID>
        <Checked>true</Checked>
        <Src>CLOSE_DOWN.PNG</Src>
      </Image>
      <Text>
        <Label>X</Label>
        <Padding>
          <Left>0</Left>
          <Top>0</Top>
          <Right>0</Right>
          <Bottom>0</Bottom>
        </Padding>
        <Effect Class=".solid">
          <Vertical>false</Vertical>
          <RightToLeft>false</RightToLeft>
          <Align>Center</Align>
          <Font>
            <Size>26</Size>
            <Style>1</Style>
            <Unit>Pixel</Unit>
            <Family>SimSun-ExtB</Family>
          </Font>
          <Color>0xFFFFFF</Color>
        </Effect>
      </Text>
    </Pressed>
  </LookAndFeel>
</Item>

<!-- 以上为真实样本（已去除无关缩进）；完整字段出现次数见样本工程 -->
```

## 关联

- 公共字段与外观：`08-widgets-common.md`
- 页面/寄存器：`07-screens.md`、`06-protocol.md`
- 字段元数据：`ocm-knowledge.json` → `templates.KeyBtn`
