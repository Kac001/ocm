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

> 真实旧工程样本中可见 `<Bk><Image>…</Image></Bk>`（多参数/金鹏工程），但本版对页面 `Bk` 图片/寄存器形式的兼容性未验证，列于 `21-discrepancies.md`（`D-02`）。生成时默认只写 `<Color>`。

## 2. 页面事件

- `OnShow`：页面显示时触发；`OnHide`：离开页面时触发。
- 结构遵循 `11-events-userdata.md`（`<Type>` + `<Data>`；`Bin` 时父文本为紧凑 HEX）。
- 历史验证显示该结构可写入 `.ocmbin`；AI 不运行编译软件，仅按结构写文件。

## 3. 页面内控件

- `<Items>` 必须存在；元素为 `<Item Type="...">`。
- 控件 ID 在**全部 Items（页面 + 键盘 + 菜单）**中唯一（`[C-507]`）。
- 字段顺序与公共字段见 `08-widgets-common.md`。
- 样本出现过的控件类型与计数（供参考，不代表必须使用）：
  `ImageDyn`、`Input`、`LinkBtn`、`Rect`、`Image`、`Text`、`CheckBtn`、`RoundRect`、`SpinBtn`、`Progress`、`Timer1`、`Clock`、`BitButton`、`Line`、`InchingBtn`、`Ellipse`、`TrendChart`、`Pointer`、`AssignBtn`、`MenuBtn`、`KeyBtn`。

### 3.1 控件顺序与层级（z-order，必须遵守）

- **`[C-520]` OCM 的方向**：`<Items>` 的顺序就是绘制/命中层级——**先写的在上层（前景），后写的在下层（背景）**。
  - 注意：竞品 VisualHMI 是“后写在上层”，**方向相反，不得照搬**。
  - 真实样本依据：T500 工程的背景图（如 800×480 `首页-ZW3.png`）位于页面 Items 的最后一项；背景形状通常出现在前景控件之后。
- **`[C-521]` 输出顺序（从前景到背景）**：
  1. **L0** 弹窗/报警浮层（如需要，人工指定放最前）
  2. **L1** 交互/动态控件：`Input`、`SpinBtn`、`CheckBtn`、`BitButton`、`LinkBtn`、`MenuBtn`、`MenuItem`、`Slider`、`Pointer`、`Progress`、`Timer1`、`InchingBtn`、`AssignBtn`、`KeyBtn`、`TrendChart`、`Bar`、`BitLamp`、`BitFieldMultiStatusLamp`、`Canvas`、`QRCode`、`TextScrolling`、`ImageSwipe`、`KbInput`、`KbLimits`
  3. **L2** 文本/时钟：`Text`、`Clock`
  4. **L3** 图标/装饰图片：非全屏 `Image`、`ImageDyn`
  5. **L4** 面板/形状：`Rect`、`RoundRect`、`Ellipse`、`Line`
  6. **L5** 全屏背景 `Image`：**必须是该页最后一项**
- **`[C-522]` 排序方式**：按上述图层做稳定排序（同层保持逻辑顺序）；**不要**按 ID 排序，也**不要**把背景/卡片写在按钮和文字前面。
- **`[C-523]` 自检**：
  - 全屏背景 `Image` 不是最后一项 → 错误；
  - 背景 `Rect/RoundRect/Ellipse` 包含其他控件时，若排在控件前面 → 错误（会盖住控件）；
  - 同一位置多个交互控件时，期望点击的控件必须更靠前。

**正确示例（前景在前，背景在后）：**

```xml
<Items>
  <Item Type="CheckBtn"> ...卡片按钮... </Item>   <!-- L1 前景 -->
  <Item Type="Text"> ...按钮说明文字... </Item>   <!-- L2 -->
  <Item Type="RoundRect"> ...卡片底图... </Item>  <!-- L4 背景，排在控件之后 -->
</Items>
```

**错误示例（会盖住内容）：**

```xml
<Items>
  <Item Type="RoundRect"> ...卡片底图... </Item>  <!-- 背景先写 → 在顶层，盖住按钮/文字 -->
  <Item Type="CheckBtn"> ... </Item>
  <Item Type="Text"> ... </Item>
</Items>
```

> 键盘 `Keyboards/*/Items` 与菜单 `Menus/*/Items` 同样遵循该顺序（先前景后背景）。
>
> 可用 `tools/check_zorder.py <工程目录>` 做只读层级审计（启发式，检查全屏背景位置与形状/控件包含关系）。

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
