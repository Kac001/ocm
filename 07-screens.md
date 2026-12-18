# 07 · 页面、事件、菜单与键盘

> 先读 `03-constraints.md`（`[C-40x]`）。菜单/键盘的详细结构见 `12-keyboards-menus.md`。

## 1. 页面结构

```xml
<Pages>
  <Page>
    <Prop>
      <ID>0</ID>
      <DefaultItem>-1</DefaultItem>
      <LCID>0x804</LCID>
      <Name>首页</Name>
      <Bk><Color>0xFFBCEE11</Color></Bk>
      <!-- 可选：<OnShow>…</OnShow> <OnHide>…</OnHide> -->
    </Prop>
    <Items>
      <Item Type="...">...</Item>
    </Items>
  </Page>
</Pages>
```

### 1.1 `<Prop>` 字段

| 顺序 | 字段 | 类型 | 说明 | 约束 |
|---|---|---|---|---|
| 1 | `ID` | int | 页面 ID，Pages 内唯一 | `[C-401]` |
| 2 | `DefaultItem` | int | 默认选中项，样本为 `-1` | `[C-405]` |
| 3 | `LCID` | hex | 语言，样本 `0x804` | `[C-406]` |
| 4 | `Name` | string | 页面名（中文允许） | `[C-506]` |
| 5 | `Bk` | struct | 页面背景 | `[C-403]` |
| 6+ | `OnShow` / `OnHide` | UserData | 页面事件，可选 | `11-events-userdata.md` |

`Bk` 已验证形式：

```xml
<Bk><Color>0xFFBCEE11</Color></Bk>
```

> 真实旧工程样本中可见 `<Bk><Image>…</Image></Bk>`（多参数/金鹏工程），但当前 v35 builder 对页面 `Bk` 图片/寄存器形式的接受度未验证，列于 `21-discrepancies.md`（`D-02`）。生成时默认只写 `<Color>`。

## 2. 页面事件

- `OnShow`：页面显示时触发；`OnHide`：离开页面时触发。
- 结构遵循 `11-events-userdata.md`（`<Type>` + `<Data>`；`Bin` 时父文本为紧凑 HEX）。
- 已经由 builder 编译验证可写入 `.ocmbin`。

## 3. 页面内控件

- `<Items>` 必须存在；元素为 `<Item Type="...">`。
- 控件 ID 在**全部 Items（页面 + 键盘 + 菜单）**中唯一（`[C-507]`）。
- 字段顺序与公共字段见 `08-widgets-common.md`。
- 样本出现过的控件类型与计数（供参考，不代表必须使用）：
  `ImageDyn`、`Input`、`LinkBtn`、`Rect`、`Image`、`Text`、`CheckBtn`、`RoundRect`、`SpinBtn`、`Progress`、`Timer1`、`Clock`、`BitButton`、`Line`、`InchingBtn`、`Ellipse`、`TrendChart`、`Pointer`、`AssignBtn`、`MenuBtn`、`KeyBtn`。

## 4. 页面命名与编号建议

- 页面 `ID` 由生成器顺序分配并保证唯一；样本中 `ID` 与控件 ID 可重复（页面 0 与控件 0 同时存在），但为可读性建议分开号段。
- `StartupPage` 必须指向有效页 ID 或 `-1`（`[C-303]`）。
- 中文页面名可用；文件名/图片名在 Linux 下大小写敏感。

## 5. 键盘与菜单

- `<Keyboards><Keyboard>` 与 `<Menus><Menu>` 结构同页面（`Prop` + `Items`），但 `Prop` 不含 `Bk`。
- 页面中的 `Input` 通过 `<Keyboard>` 引用键盘 `Prop/ID`（样本：`65534` 表示无/默认、`65535` 及 `4096–4100` 为自定义/预定义键盘，具体语义 **TBD**）。
- `MenuBtn` 的 `<Menu>` 引用菜单 `Prop/ID`（样本：`5120`、`5121`）。
- 示例工程中键盘 `Prop/ID` 使用 `4096+`，菜单 `5120+`；自定义时避免与页面/控件 ID 冲突语义，详见 `12-keyboards-menus.md`。

## 6. 页面生成检查清单

1. 至少 1 页，`ID` 唯一；
2. `Bk` 存在，颜色 `0xFFRRGGBB`；
3. `Items` 存在；
4. 所有控件 Type 在 32 类内；
5. 引用键盘/菜单/图片/寄存器都存在；
6. `StartupPage` 有效；
7. 坐标不完全越界（`[C-510]`）。
