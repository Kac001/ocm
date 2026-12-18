# 12 · 键盘与菜单

> 约束见 `03-constraints.md`；样本：T500（2 键盘）、金鹏（5 键盘 + 3 菜单）、监护仪（5 键盘）。

## 1. 键盘 `<Keyboards>`

### 1.1 结构

```xml
<Keyboards>
  <Keyboard>
    <Prop>
      <ID>4098</ID>
      <DefaultItem>-1</DefaultItem>
      <LCID>0x804</LCID>
      <Name>系统预定义-全键盘-横屏-黑色</Name>
    </Prop>
    <Items>
      <Item Type="KeyBtn">
        <Locked>true</Locked><Name /><ID>60070</ID>
        <X>687</X><Y>51</Y><Width>72</Width><Height>35</Height>
        <Code>0x1B</Code>
        <LookAndFeel>...</LookAndFeel>
      </Item>
      ...
    </Items>
  </Keyboard>
</Keyboards>
```

- 与 `<Page>` 相同结构（`Prop` + `Items`），但 **`Prop` 不含 `Bk`**（样本如此）。
- 键盘 `Prop/ID` 样本值：`4096`、`4097`、`4098`、`4099`、`4100`。
- 子控件主要是 `KeyBtn`（键码按钮）；样本中也有其他按钮类型（按预定义键盘内容而定）。

### 1.2 子控件 `KeyBtn`

| 字段 | 说明 |
|---|---|
| 公共字段 | `Locked/Name/ID/X/Y/Width/Height` |
| `Code` | 键码（`0x1B`=Esc、`0x2B` 等；十六进制） |
| `LookAndFeel` | 正常/按下外观（图片+文本+字体） |

键码表（ASCII/虚拟键）可按样本提取；样本出现 `0x1B`、`0x2B`、`0x5C`、`0x25` 等。

### 1.3 引用

- `Input` 的 `<Keyboard>` 字段引用键盘 `Prop/ID`：样本 `65534`（出现 638 次）、`4099`（182 次）、`65535`（114 次）。
- `65534`/`65535` 的精确语义（默认/无键盘/自定义）**TBD**；生成时若工程含键盘，引用其 `Prop/ID` 最稳妥。

### 1.4 系统预定义键盘

套件 `keyboards_pinyin/keyboard_<W>x<H>/`（含 `keyboard.ocmkbd` 与 PNG）：
`1024x600, 240x320, 272x480, 320x240, 320x480, 480x272, 480x320, 480x480, 480x640, 480x800, 480x854, 600x1024, 600x800, 640x480, 720x720, 800x480, 800x600, 854x480`。

## 2. 菜单 `<Menus>`

```xml
<Menus>
  <Menu>
    <Prop><ID>5120</ID><DefaultItem>-1</DefaultItem><LCID>0x804</LCID><Name>菜单0</Name></Prop>
    <Items>
      <Item Type="MenuItem">
        <Locked>false</Locked><Name /><ID>107</ID>
        <X>246</X><Y>136</Y><Width>71</Width><Height>28</Height>
        <Reg>361</Reg>
        <SrcType>Static</SrcType>
        <SrcStatic>其他3</SrcStatic>
        <LookAndFeel>...</LookAndFeel>
      </Item>
    </Items>
  </Menu>
</Menus>
```

- 菜单 `Prop/ID` 样本值：`5120`、`5121`、`5122`。
- `MenuBtn` 的 `<Menu>` 字段引用菜单 `Prop/ID`（样本 `5120`、`5121`）。
- `MenuItem` 字段见 `09-widgets/f3-menuitem.md`。

## 3. 生成建议

- 需要文本输入时：**优先使用套件预定义键盘资源**或在工程内保留已有键盘；不凭空生成复杂键盘布局；
- 需要菜单时：生成 `<Menu>` + `MenuItem`（`SrcType=Static`，`SrcStatic=<显示文本>`）；
- 所有 Items 的 `ID` 必须与页面、其他键盘/菜单的控件 ID 全局唯一（`[C-507]`）。
