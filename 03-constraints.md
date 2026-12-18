# 03 · 全局约束（唯一事实源）

> **任何写入/生成 `.ocmprj` 及配套文件前必须完整阅读本文件。**
> 本文件是 `[C-xxx]` 的唯一定义处；其他文档只引用编号。`[D-xx]` 见 `21-discrepancies.md`。
> 标注 **TBD** 的条目为尚未实测验证，只可作建议，不得当作硬保证。
> 来源缩写：`样本` = 3 个真实 `.ocmprj` 工程；`套件` = v35 套件文件；`逆向` = exe/dll 逆向与历史环境实测；`协议` = 串口/固件逆向。

## C-00 元规则

- **[C-001]** 文档优先级：`03-constraints.md` > 主题文档 > `09-widgets/` 示例 > 用户口头描述；冲突时以本文件为准并记录 `[D-xx]`。
- **[C-002]** 任何生成/修改操作前必须已加载 `00-index.md` 与 `03-constraints.md`，以及所用控件的 `09-widgets/` 文档。`逆向/协议`
- **[C-003]** 约束数值只在 `03-constraints.md` 定义；其他文档引用编号，不得复述后自行改写。
- **[C-004]** 禁止编造文档与样本中不存在的字段、枚举值、协议命令；必须标 `TBD` 并写入交付假设。
- **[C-005]** 所有未验证项必须显式标注 `TBD` 或 `[D-xx]`，不得在交付说明中声称“已验证/可烧录”。
- **[C-006]** 生成物不得依赖 Web 版服务/数据库；本包仅描述文件与协议。
- **[C-007]** AI 的生成方式是**直接写工程文件**（允许使用自身图像生成/绘制能力直接产出 PNG/BMP 素材，见 `[C-715]`）；不得为了生成而启动、调用、自动化、驱动或依赖任何目标工程软件（Visual OCM、builder、mfg、firmware、Web 服务、Wine、GUI/CLI 等）。`规则`
- **[C-008]** 文档中出现的原版程序/模块名称仅用于说明字段来源、格式兼容性或历史验证，不构成操作步骤；不得由名称推断需要运行该程序。`规则`

## C-10 需求澄清（详见 `02-clarify.md`）

- **[C-101]** 以下缺失时**必须**向用户确认，不得静默假设：设备型号、页面与核心功能、寄存器/通信、交付级别（仅源文件 / 需同时直接生成二进制产物）。字体默认使用仓库 `assets/fonts/`，无需询问；图片素材若用户未提供，按 `[C-710]`/`[C-711]` 默认生成或取用仓库素材，不因此阻塞生成（仅需在交付说明标注来源）。`规则`
- **[C-102]** 可自动采用默认值并在交付中标注：主题色、字体 ID（默认 `assets/fonts/fonts.xml`，默认勾选 15/16/17）、图片生成策略（默认生成/绘制或取 `assets/themes/`）、启动页、LCID、网格、控件默认尺寸、自动分配的控件 ID 与寄存器地址、输出目录。
- **[C-103]** 用户明确表示“按默认/随便/你看着办”时使用标准模板生成，并输出完整假设清单。
- **[C-104]** 澄清每轮最多 3 个问题；最多 2 轮；仍不明确转草案模式。
- **[C-105]** 必问项缺失且用户拒绝补充时，只能生成“**草案**”，不得声称可直接使用/可烧录/可投产。
- **[C-106]** 每次生成必须输出 `README_generated.md`，包含：需求、型号、页面/寄存器/控件清单、假设、未确认/未验证项、约束版本。

## C-20 工程根与型号

- **[C-201]** `Target` 必须是 `models/{2d,3d,4d,5d}.xml` 中存在的 `Model ID`（v35 共 57 个；列表见 `ocm-knowledge.json`）。`套件`
- **[C-202]** 画面尺寸由型号的 `<HorzRes>/<VertRes>` 决定，不得自行指定分辨率；生成控件前先读取型号宽高。`套件`
- **[C-203]** 新建/打开工程后不得直接替换 `Target` 来“换设备”；必须走“转换设备”流程（按比例缩放/重排），否则坐标与资源失配。`逆向`
- **[C-204]** 工程根元素固定为 `<Project VerMinor="5" VerMajor="3" Target="<modelId>">`（套件 v35 对应值；其他版本需读取工程版本再定）。`样本`
- **[C-205]** 根下子元素按顺序输出：`Settings` → `Pages` → `Keyboards?` → `Menus?` → `Regs?` → `Images?`（`?` 表示可省略；样本顺序如此）。`样本`
- **[C-206]** 文件首行为 `<?xml version="1.0" encoding="UTF-8"?>`；读写按 UTF-8（样本含中文名称/文本）。`样本`

## C-30 Settings

- **[C-301]** `<Settings>` 字段顺序：`Rotation`、`Name`、`StartupPage`、`JpegQuality`、`JpegMinLength`、`Grid`。`样本`
- **[C-302]** `Rotation` 样本实测值为 `0`；其他取值（90/180/270 或枚举）**TBD**，未实测前使用 `0`。`样本`
- **[C-303]** `StartupPage` 必须等于某页 `<Prop><ID>`，或 `-1`（样本中存在 `-1`）；不得指向不存在的页。`样本`
- **[C-304]** `JpegQuality` 样本值 85/100；`JpegMinLength` 样本值 3000/0；取值范围 **TBD**，未确认前按示例使用。`样本`
- **[C-305]** `<Grid><Color>` 为 `0xAARRGGBB`；`Width/Height` 为正整数（样本 4/4）。`样本`

## C-40 页面

- **[C-401]** 页面 `<Prop><ID>` 在 Pages 内唯一（样本无重复）；页面至少 1 页。`样本`
- **[C-402]** 页面 `<Prop>` 子元素顺序：`ID`、`DefaultItem`、`LCID`、`Name`、`Bk`，可选 `OnShow`、`OnHide`（在 `Bk` 之后）；`[C-205]` 与 `11-events-userdata.md`。`样本/逆向`
- **[C-403]** 页面背景 `<Bk>` 必须存在；已验证形式为 `<Color>0xAARRGGBB</Color>`。`样本`
- **[C-404]** 每页必须包含 `<Items>` 元素（可为空的 `<Items />`）；控件作为 `<Item Type="...">` 直接子元素。`样本`
- **[C-405]** 每页 `<Prop>` 必须有 `ID`、`LCID`、`Name`、`Bk`、`DefaultItem`（样本均存在，`DefaultItem` 常为 `-1`）。`样本`
- **[C-406]** `LCID` 用十六进制字符串（如 `0x804`，简体中文）。`样本`
- **[C-407]** 页面内控件坐标以像素为单位，原点左上；`X/Y/Width/Height` 为整数。`样本`

## C-50 控件（通用）

- **[C-501]** 只允许生成 32 种已验证可用 Type；`Animation`、`Touch` 本版格式不支持（`[D-01]`）。`逆向/样本`
- **[C-502]** 每个 `<Item>` 的第一个属性是 `Type="<Type>"`；不允许其他属性（样本中仅 `Type`）。`样本`
- **[C-503]** 公共字段前缀顺序：`Locked`、`Name`、`ID`、`X`、`Y`、`Width`、`Height`（`Line` 例外：`ID`、`Locked`、`X1`、`Y1`、`X2`、`Y2`、`Color`）。`样本`
- **[C-504]** 布尔值写小写 `true` / `false`。`样本`
- **[C-505]** 颜色写 `0xAARRGGBB` 十六进制（如 `0xFFFFFFFF`、`0xFF000000`）；不得写 `#RRGGBB`。`样本`
- **[C-506]** `<Name />` 允许为空；中文/特殊字符按 XML 转义（`&amp;`、`&lt;`、`&gt;`、`&quot;`），文本换行可用 `\r\n` 字面实体或实际字符。`样本`
- **[C-507]** 所有 `Items`（Pages + Keyboards + Menus）中控件 `ID` 必须唯一（样本 3 个工程均无重复；页面 `Prop/ID` 可与控件 ID 重复）。`样本`
- **[C-508]** 工程内 `Item` 数量上限/ID 上限/字符串长度上限 **TBD**；不得以“无限制”宣称。`TBD`
- **[C-509]** 需要寄存器的控件必须写合法 `Reg` 地址（见 `08-widgets-common.md` 的必需 Reg 列表）；无寄存器绑定时不保证功能正确。`样本`
- **[C-510]** 控件完全超出型号分辨率区域属错误；部分超出属警告（样本存在部分越界控件）。`逆向`
- **[C-511]** 控件引用图片时，`Src` 必须存在于 `images/` 且与 `Images` 中 `Src` 一致（大小写敏感）；`File`/`Image`/`PointerImage`/`BkImage` 结构见 `10-images-fonts.md`。`样本`
- **[C-512]** `LookAndFeel` 可为自闭合 `<LookAndFeel />` 或含 `Normal`/`Pressed` 的完整结构；字段顺序按 `08-widgets-common.md`。`样本`
- **[C-513]** 每个控件的字段仅可使用其自身文档列出的字段（`09-widgets/`）；未见字段标 `TBD`，禁止臆造。`样本/逆向`
- **[C-514]** 文本类默认 `BkMode=Trans`；`BkMode=Color` 时须提供 `BkColor`（样本一致）。`样本`
- **[C-516]** **静态写入值必须匹配目标寄存器类型**：`SrcStatic` / `Value` / `Data` 等写入寄存器的静态数据必须按 `Reg` 的 `Type` 校验——`U8`/`U16`（以及其他数值型）只能是范围内的十进制整数（如 `U8` 0–255，且满足 `Min`/`Max`）；只有 `STR` 才可写文本。`MenuItem`、`AssignBtn` 等控件的显示文案必须放在 `LookAndFeel/*/Text/Label`，`SrcStatic` 只放写入值；数值寄存器的 `SrcStatic` 写中文/非数字会被 builder 判为“未能将静态数据转换成无符号整数”。`样本/逆向`
- **[C-515]** **对齐方式必填且不得为空**：所有带 `Align` 字段的控件（`Text`、`Input`、`Clock`、`KbInput`、`KbLimits`、`TextScrolling`）以及按钮 `LookAndFeel/*/Text/Effect/Align` 必须写出合法的非空值；不得省略、不得留空。按 UI/交互语义选择：
  - 文本框类（控件顶层 `Align`，样本已验证值）：普通标签/说明/多行文本用 `TopLeft`；卡片/面板标题、居中提示用 `TopCenter`；右上角时间/状态/右对齐数值用 `TopRight`。
  - 输入类 `Input`：数值输入框用 `TopCenter`；左对齐文本输入用 `TopLeft`；右对齐金额/状态用 `TopRight`。
  - 按钮/菜单外观（`LookAndFeel`）：普通按钮标签用 `Center`；菜单/列表项用 `MiddleLeft`；特殊顶部/底部标签可用 `TopCenter`/`BottomCenter`（样本出现值）；不得留空。
  - `Clock`：顶栏时间用 `TopRight`（或 `TopCenter`）；不得留空。
  - `Progress` 的文本位置使用 `<Text><Pos>Center|Follow</Pos></Text>`（不是 `Align`）；若生成 `Text` 子结构则 `Pos` 必须非空。
  - 无法判断时默认：文本 `TopLeft`、按钮 `Center`、输入 `TopCenter`，并在 `README_generated.md` 记录。`规则/样本`
- **[C-520]** **z-order 方向（OCM 专属）**：`<Items>` 子元素顺序即绘制与触摸命中的层级——**先写的在上层/前景，后写的在下层/背景**。真实样本中背景图/背景形状通常位于列表末尾；与竞品“后写在上层”相反，禁止照搬竞品方向。`样本`
- **[C-521]** **图层输出顺序（前景→背景）**：L0 弹窗/报警浮层（人工指定） → L1 交互/动态控件 → L2 `Text`/`Clock` → L3 图标/装饰图片（非全屏 `Image`/`ImageDyn`） → L4 面板/形状（`Rect`/`RoundRect`/`Ellipse`/`Line`） → L5 全屏背景图（必须为该页**最后一项**）。`规则`
  - L1：`Input`、`SpinBtn`、`CheckBtn`、`BitButton`、`LinkBtn`、`MenuBtn`、`MenuItem`、`Slider`、`Pointer`、`Progress`、`Timer1`、`InchingBtn`、`AssignBtn`、`KeyBtn`、`TrendChart`、`Bar`、`BitLamp`、`BitFieldMultiStatusLamp`、`Canvas`、`QRCode`、`TextScrolling`、`ImageSwipe`、`KbInput`、`KbLimits`。
  - 全屏背景图判定：`Image` 的宽 ≥ 页面宽×0.8 且高 ≥ 页面高×0.8（或 `X≤0,Y≤0,Width≥页宽,Height≥页高`）。
- **[C-522]** **分层排序规则**：生成页面时必须按 `[C-521]` 图层做**稳定排序**（同层保持原有逻辑顺序）；禁止按控件 ID、XML 创建顺序或“所有类型分组”随意输出。背景/卡片必须在控件与文字之后，全屏背景图必须是该页最后一个 Item。`规则`
- **[C-523]** **z-order 自检**：
  1. 全屏背景 `Image` 若存在，必须是该页最后一项；
  2. 若 `Rect`/`RoundRect`/`Ellipse`（`Filled=true`）或大图包含其他 Item 中心点且面积明显更大，则其索引必须**大于**被包含的前景 Item（即排在后面）；
  3. 同一位置有多个交互控件时，期望被点击的控件必须更靠前；
  4. 不满足时不得交付，先按 `[C-522]` 重新排序并记录在 `README_generated.md`。`规则`
- **[C-524]** **禁止“纯文本 LookAndFeel”作为按钮可见文案**：
  - 实测：`LookAndFeel/Normal|Pressed/Text` 只有在同一状态存在 `LookAndFeel/Normal|Pressed/Image`（带 `Src`）时才会在**演示/设备模式**渲染；没有图像皮肤的 `LookAndFeel` 文本在**编辑模式**可能正常显示，但演示模式/设备上会消失（Simulator 只走图像皮肤绘制路径）。
  - 生成工程时必须二选一：
    1. **推荐**：按钮不写 `LookAndFeel/Text`（`LookAndFeel` 可空或只放 Image）；文案用独立 `Text` 控件叠加，`Font` 使用位图字体 `15`/`16`/`17`，`Align=TopCenter`/`TopLeft`，`Color` 与按钮对比清晰；
    2. 或为该按钮的 `Normal` 与 `Pressed` 都提供 `LookAndFeel/*/Image`（真实按钮皮肤 PNG，高引用 ID ≥8193），文案才可放在 `LookAndFeel/*/Text`。
  - 禁止只写 `LookAndFeel/Text` 而不写同状态 `Image`（否则按钮在演示模式无文字）。`逆向/实测`
- **[C-525]** 若采用“按钮 + 独立 Text 叠加”：`Text` 控件必须在按钮背景形状（`RoundRect/Rect`）之前写入（保证在背景之上），并保证其位置/尺寸覆盖按钮；如果按钮自身带不透明 `LookAndFeel/Image`，叠加 Text 必须放在按钮 Item 之前（更靠前）或用 `LookAndFeel/Text`（配合 Image），否则会被按钮图片盖住。`规则`

## C-60 寄存器

- **[C-601]** `<Regs><Reg>` 的 `Addr` 在工程内唯一，且不与 `config/sysregs.xml` 中系统寄存器地址冲突（若需共存）。`样本`
- **[C-602]** `<Reg>` 字段顺序：`Addr`、`Name`、`Comment`、`Readable`、`Writable`、`Notify`、`Type`、`[Min]`、`[Max]`、`Ini`、`[LCID]`。`样本`
- **[C-603]** `Type` 取值仅 `U8`、`U16`、`STR`（样本可见）；其他类型 **TBD**。`样本`
- **[C-604]** 数值型默认范围（样本/常识，边界 **TBD**）：`U8` 0–255、`U16` 0–65535；`STR` 用 `Max` 表示最大字符数。`样本`
- **[C-605]** `Readable` / `Writable` / `Notify` 为布尔；`Notify=true` 表示变化上报（样本中存在）。`样本`
- **[C-606]** 控件 `Reg` 引用应为地址数值（十进制），地址范围参考 `06-protocol.md`；未分配地址由生成器顺序分配并记录。`样本`
- **[C-607]** 地址模式：样本存在 `0–`（数据寄存器）与 `65280+`（`0xFF00+`，系统/保留区）两类；自定义寄存器建议避开 `0xFF00+`。`样本/TBD`
- **[C-519]** **`STR` 寄存器必须写 `<LCID>`**（样本为 `0x804`，位于 `Ini` 之后）：缺少 `LCID` 的 STR 寄存器定义无效，绑定的 `Input` 控件会被 builder 报“没有指定寄存器”。数值型 U8/U16 样本无 LCID，可不写。`样本/逆向`

## C-70 图片、字体、资源

- **[C-701]** `<Images><Image>` 字段顺序：`ID`、`Checked`、`Src`、`Width`、`Height`；`ID` 工程内唯一。`样本`
- **[C-702]** `Src` 是 `images/` 下的文件名（可含中文）；必须与磁盘文件逐字符/大小写一致。`样本`
- **[C-703]** 图片格式实测含 `.bmp`、`.png`（`files.xml` 记录 MD5 列表）；`Width/Height` 必须与图片实际尺寸一致。`样本`
- **[C-704]** `fonts/fonts.xml` 每个 `<Font>` 字段顺序：`Checked`、`ID`、`Type`、`Height`、`Name`、`SBCBpp`、`SBCWidth`、`SBCFile`、`[MBCBpp]`、`[MBCWidth]`、`[MBCFile]`；只可引用文件中存在的字体 ID。`样本`
- **[C-705]** 字体文件（`*.bin`）与 `fonts.xml` 中文件名必须一致；不得引用未提供的字体。`样本`
- **[C-706]** `images/files.xml` 是图片哈希索引（`Src` + MD5），可选生成；缺省不影响打开，但重新生成时建议同步。`样本`
- **[C-707]** 默认字库位于仓库 `assets/fonts/`：AI **必须**将 `assets/fonts/fonts.xml` 与 `.bin` 复制到 `<project>/fonts/`（15 个注册字体 + 16 个 bin）；即使工程没有文本类控件，也必须带 `fonts/fonts.xml` 与默认 `.bin`。`规则`
- **[C-708]** 控件 `Font` 必须引用工程 `fonts/fonts.xml` 中**存在且 `Checked=true`** 的字体 ID；未指定时只用默认勾选 ID `15`/`16`/`17`（不要用 `11`，默认字库中它未勾选）。`规则`
- **[C-517]** **所有“图像引用结构”的 `<ID>` 规则**（`Item Type="Image"` 的 `<File>`、`LookAndFeel/Normal|Pressed/Image`、`PointerImage`、`BkImage`、`ImageOn`/`ImageOff` 等带 `Src` 的结构）：必须使用独立的图像引用 ID，**从 `8193`（0x2001）起分配**，不得使用 `<Images>` 图片库 ID（0..N）或 <8192 的低 ID。
  - `Item Type="Image"` 用低 ID/库 ID 时 builder 直接报“没有有效的图像文件”；
  - `LookAndFeel/*/Image` 用低 ID 时 builder 可能编译不报错，但不会把这些图片编译进 `.ocmbin`，运行时按钮图片缺失/不绘制；
  - `<Images><Image><ID>` 是图片库条目 ID（可保持 0..N）；`ImageDyn.IDBase` 按样本使用图片库 ID（不适用本条的 8193 规则）。`逆向/样本`
- **[C-518]** 字体 ID 是否有效取决于 `fonts/fonts.xml` 的 `Checked`：被控件引用的字体必须 `Checked=true`；`Checked=false` 的字体即使存在也会被 builder 判为“没有指定字体或字体无效”。需要 12px 等未勾选字体时，必须先把对应 `<Font>` 的 `Checked` 改为 `true`（或改用已勾选 ID 15/16/17）。`逆向/样本`
- **[C-710]** **默认必须有图片**：除用户明确要求纯色/无图界面外，`images/` 与 `<Images>` 必须至少含 1 张实际 PNG/BMP 图片并登记；空 `images/`（仅 `.keep`）不得作为默认交付。`规则`
- **[C-711]** **图片生成优先级**：用户提供素材 > AI 图像生成（图标/插图/背景） > 程序化绘制（精确尺寸几何/图标） > 仓库 `assets/themes/` 素材；任一方式都必须产出实际文件并登记到 `<Images>`。`规则`
- **[C-712]** **参数/交互控件必须使用真实控件，不能用图片代替**：`Input`、`SpinBtn`、`CheckBtn`、`BitButton`、`Slider`、`Progress`、`Timer1`、`InchingBtn`、`AssignBtn`、`KeyBtn`、`LinkBtn`、`MenuBtn`、`MenuItem` 等必须保留真实 `Item Type` 与行为字段（`Reg`/`Value`/`Delta`/`Link` 等）；图片只能作为装饰、图标、背景或 `LookAndFeel` 外观，禁止用 `Image`/`ImageDyn`/静态图片冒充输入、滑块、按钮、进度条、参数显示或报警操作。`规则`
- **[C-713]** 图片规格：PNG/BMP；放到 `images/`，`Src` 大小写一致、建议 ASCII 文件名；`<Images>` 中 `Width/Height` 必须等于实际像素；图片中不得烘焙会动态变化的文字/数值（文字用 `Text`/`Input`）；动态图 `IDBase` 连续规则见 `[D-06]`。`规则`
- **[C-714]** `README_generated.md` 必须列出每张图片的来源（用户提供 / AI 生成 / 程序化绘制 / 仓库 `assets/themes`）与用途，并标注显示效果未经真机验证。`规则`
- **[C-715]** 允许 AI 使用**自身具备的图像生成或绘制能力**直接产出 PNG/BMP 文件并写入工程；这属于素材创作/写文件，不属于被禁止的“操控目标软件生成工程”。仍禁止调用 Visual OCM、builder、mfg、firmware、Web 服务、Wine、GUI/CLI 等。`规则`

## C-80 可选二进制产物（默认不生成）

- **[C-801]** 工程源文件目录**必须**包含：`project.ocmprj`、`config/initparams.xml`、`config/sysregs.xml`（来源于 `assets/config/`）、`fonts/`（`fonts.xml` + `.bin`，来源于 `assets/fonts/`）、`images/`（**目录必须存在；默认至少 1 张已登记图片，除非用户明确要求纯色/无图界面**，见 `[C-710]`）、`output/`（**必须存在的空目录**，供原版编译写入 `output/project.ocmbin`）、`README_generated.md`；AI 不运行任何编译/生成软件。`规则`
- **[C-802]** 生成方式：AI 直接写文件；禁止启动/调用/自动化任何目标工程软件（Visual OCM、builder、mfg、firmware、Web 服务等）来生成工程文件或二进制产物；AI 自身图像生成/绘制能力见 `[C-715]`。原版程序名称仅用于格式来源/兼容性说明。`规则`
- **[C-803]** 若用户明确要求二进制产物：只能按 `13-binary-formats.md` 直接写文件；`.ocmmfg` 命名为 `output/<工程名>.ocmmfg`；`.ocmbin` 仅部分格式已知，不承诺可完整生成，必须标 TBD。`规则`
- **[C-804]** `.ocmmfg` 头 `0x168` 字节，magic `4F 43 4D 00 4D 46 47 00`；9 条 16 字节段记录；数据段按 type 1..9 存放，偏移按 `offset += offset & 0x1ff` 对齐；CRC32 为标准 CRC32。`逆向`
- **[C-805]** `.ocmbin` 头/段表仅部分已知（`$PRJBIN$`、段描述符表等）；缺失字段不得臆造，禁止通过运行外部软件补全。`规则/TBD`
- **[C-806]** `.ocmbin` 的 magic 为 `$PRJBIN$`；头/段表细节见 `13-binary-formats.md`；不得伪造“生成成功”的结论。`逆向`
- **[C-807]** 默认设备配置位于仓库 `assets/config/{initparams.xml,sysregs.xml}`：AI 必须复制到 `<project>/config/`，不得自行编造 `CurveBuf`/系统寄存器；该模板来自 `OCM800480T500-5D` 样本，跨型号时按型号确认并在假设中标注（TBD）。`规则`
- **[C-808]** 交付 zip 时：必须保留 `output/`、`images/` 等目录项（空目录也要写入 zip，或放 `.keep` 占位，解压后 `output/` 必须存在）；非 ASCII 文件名必须写 UTF-8 标志（避免 GBK 未标记导致乱码），建议预览等文件用 ASCII 名。`规则`
- **[C-809]** 默认交付只含标准工程目录与 `README_generated.md`；不包含 `tools/`、`preview/`、生成脚本等非工程内容（用户明确要求保留时除外，且需在 README 说明）。`规则`

## C-90 通信与固件

- **[C-901]** 设备串口帧（`helper.ocmfav` 样本约定）：`A5 5A | len_be16 | cmd | params...`，`len = 1 + params 长度`（不含帧头/长度字段）；是否带 CRC/ACK、字节序由 `config/initparams.xml` 的 `[Comm]` 决定（`CmdCRC`/`CmdACK`/`CmdHdr`/`CmdVarLE`）。`协议/样本`
- **[C-902]** RUP 资源更新帧：`A5 5A | len_be16 | payload | crc16_be`，`len = payload.length + 2`；CRC16=Modbus（poly 0xA001，init 0xFFFF）覆盖 payload；CRC32 为标准 CRC32 大端。`协议/逆向`
- **[C-903]** 固件串口升级：握手 `A5 5A 00 09 80 FF 00 "update"` 期待 `C3 3C A5 5A`；固件头 `A5 5A 3C C3 | size_be32 | crc32_be32` 期待 `0xFC`；数据帧期待 `0xFC`。`协议/逆向`
- **[C-904]** `.ocmfw` 头 `0x100` 字节：`+0x00` `OCM.FWU\0`、`+0x08` size u32 LE、`+0x0c` 16 字节 MD5、`+0x1c` 型号 ASCII（≤0x48）、`+0x80` 备注（≤0x80）；其后为原始固件。`协议/逆向`
- **[C-905]** USB 设备 VID `0x0ADC` / PID `0x0021`（`CProjUsb`）；本包不含 USB 读写实现细节。`逆向`
- **[C-906]** 固件/RUP/串口行为在无真机环境下均属**未真机验证**；交付必须列出需真机回归项。`TBD`

## C-95 交付

- **[C-951]** 生成后必须执行机器校验：型号存在、Type 在 32 类内、必填字段齐全、ID 唯一、寄存器引用存在、图片/字体引用存在，`fonts/fonts.xml` 与所有被引用 `.bin` 存在；默认检查 `images/` 至少有 1 张图片且已登记 `<Images>`（`[C-710]`），并确认参数类控件不是图片替代（`[C-712]`）、所有 `Align` 非空且合法（`[C-515]`）、静态写入值匹配寄存器类型（`[C-516]`）、`Image` 的 `File.ID` 不复用图片库 ID（`[C-517]`）、引用字体为 `Checked=true`（`[C-518]`）、STR 寄存器带 `LCID`（`[C-519]`）。`规则`
- **[C-952]** 任何“原版完全一致/100% 一样”的表述禁止在未逐项回归前使用；差异见 `21-discrepancies.md`。`规则`
- **[C-953]** 未经用户明确指令，不得执行 git commit/push；生成物放入独立目录，默认不覆盖仓库源码。`规则`
