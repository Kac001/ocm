# 00 · 入口与加载规则

> 本文件是文档包入口。**任何生成/写入 `.ocmprj` 或相关文件的操作，必须先加载本文件、`03-constraints.md` 与 `04-generation-scope.md`。**
> 本文件不复述约束数值；约束仅在 `03-constraints.md` 定义 `[C-xxx]`，差异/未验证项仅在 `21-discrepancies.md` 定义 `[D-xx]`。

## 0. 一句话原则

**AI 的任务是直接写工程文件，不是操控软件。**
不得为了生成而启动/调用/自动化 Visual OCM、builder、mfg、firmware、Web 服务、Wine、GUI 或 CLI；原版程序名称只用于说明格式兼容性或来源。详见 `04-generation-scope.md`。

## 1. 强制加载顺序

```text
1) 00-index.md             ← 当前文件（加载规则 + 路由）
2) 03-constraints.md       ← 全局约束唯一事实源（必须读完）
3) 04-generation-scope.md  ← 生成边界（必须读完）
4) 02-clarify.md           ← 需求不完整/模糊时加载（先澄清再生成）
5) 01-file-format.md       ← 写 XML 前
6) 05-project.md + 07-screens.md + 08-widgets-common.md  ← 组装工程前
   └─ 生成前从仓库 assets/fonts/ 复制 fonts/（[C-707]）
7) 09-widgets/<家族>.md    ← 仅加载实际使用的控件类型
8) 10-images-fonts.md  ← 默认必读（图片生成策略与参数控件规则）
   06-protocol.md / 11-events-userdata.md / 12-keyboards-menus.md  ← 按需
9) 13-binary-formats.md    ← 仅当用户明确要求直接生成二进制产物时（默认不生成）
10) 14-protocol-reference.md ← 仅当查询固件/协议格式参考时
11) 20-template-schema.md  ← 需要生成属性模板/表单元数据时
12) 21-discrepancies.md    ← 涉及 TBD 字段/协议/版本差异时必读
```

## 2. 文档地图

| 主题 | 文档 | 何时读 |
|---|---|---|
| 生成边界（核心） | `04-generation-scope.md` | **每次必读**：确认只写文件、不操控软件 |
| 格式/编码/XML 规范 | `01-file-format.md` | 生成/修改 XML |
| 需求澄清 | `02-clarify.md` | 用户需求模糊或信息缺失 |
| 约束（唯一事实源） | `03-constraints.md` | **每次生成前必读** |
| 工程/型号/Settings | `05-project.md` | 建工程、选型号、换型号 |
| 通信/寄存器 | `06-protocol.md` | 寄存器、串口指令、协议数据 |
| 页面/菜单/键盘 | `07-screens.md` | 页面结构、页面事件、**z-order 层级顺序** |
| 控件公共规则 | `08-widgets-common.md` | 任何控件 |
| 单控件字段 | `09-widgets/f*.md` | 使用某类型控件 |
| 图片/字体 | `10-images-fonts.md` | **默认必读**：生成图片、引用图片、复制默认字库；参数控件禁止图片替代 |
| 用户数据/事件 | `11-events-userdata.md` | OnShow/OnHide、按钮 Data |
| 键盘/菜单 | `12-keyboards-menus.md` | 键盘/菜单页 |
| 可选二进制格式 | `13-binary-formats.md` | 需要 AI 直接写 `.ocmbin`/`.ocmmfg` 时（默认不生成） |
| 固件/协议参考 | `14-protocol-reference.md` | 只需查协议/固件文件格式时 |
| 属性模板 | `20-template-schema.md` | 生成模板/表单/元数据 |
| 已知差异 | `21-discrepancies.md` | 任何标注 `TBD`/`[D-xx]` 的场景 |

## 3. 约束引用规则

- `[C-xxx]` 只在 `03-constraints.md` 定义数值/规则；其他文档只引用编号，不复述具体数值。
- `[D-xx]` 只在 `21-discrepancies.md` 定义。
- 发现文档冲突时：**03/04 > 其他主题文档 > 示例**；并记录为 `[D-xx]` 待修正。
- 不得凭印象编造字段/枚举/范围；未在文档与样本中出现的字段，必须标 `TBD` 并写入输出假设。

## 4. 生成前的自检（Gate）

1. 是否已确认设备型号？未确认 → 加载 `02-clarify.md`，不得直接写文件。
2. 是否已读取 `03-constraints.md` 与 `04-generation-scope.md`？参数 > 3 个或含控件/寄存器 → 必读。
3. 是否加载了所有用到控件类型的 `09-widgets/` 文档？
4. 是否检查 `21-discrepancies.md` 中与当前版本/控件相关项？
5. 是否只做“直接写文件”，没有计划调用/依赖任何软件？
6. 生成后是否读取 `schema/ocmprj.xsd` 或 `ocm-knowledge.json` 做自检（纯读文件）？
7. 是否已包含 `config/`（来自 `assets/config/`）、`fonts/`（来自 `assets/fonts/`）、`output/` 空目录，并按 zip 规则打包（`[C-707]`、`[C-807]`、`[C-808]`）？
7a. 是否默认包含至少 1 张图片并登记 `<Images>`，且所有参数/交互控件都是真实控件而非图片替代（`[C-710]`、`[C-712]`）？
7b. 是否按 z-order 输出 `<Items>`：交互控件/文字在前、面板/背景在后、全屏背景图最后；没有把 `RoundRect/Rect` 写在按钮/文字前面（`[C-520]`–`[C-523]`）？可运行 `tools/check_zorder.py` 审计。
7c. 所有带 `Align` 的控件与 `LookAndFeel/*/Text/Effect/Align` 是否写了非空且符合 UI/交互语义的值（`[C-515]`）？可运行 `tools/check_align.py` 审计。
7d. 是否满足编译语义：Image 的 `File.ID` 不复用图片库 ID（`[C-517]`）、引用字体 `Checked=true`（`[C-518]`）、STR 寄存器有 `LCID`（`[C-519]`）、`SrcStatic` 匹配寄存器类型（`[C-516]`）？可运行 `tools/check_refs.py` 审计。
7e. 是否存在“只有 `LookAndFeel/Text`、没有同状态 `Image`”的按钮（演示模式会丢文字，`[C-524]`）？需要按钮文字时是否已用独立 `Text`（位图字体）或补齐 `LookAndFeel/*/Image`？
8. 是否不包含 `tools/`、`preview/` 等非工程内容（`[C-809]`）？
9. 交付是否包含 `README_generated.md` 的假设清单与未验证项（`[C-106]`）？

## 5. 术语

| 术语 | 含义 |
|---|---|
| 工程 / project | `.ocmprj` XML 文件及其所在目录（images/config/fonts/output） |
| 页面 / page | `<Pages><Page>`，含 `<Prop>` 与 `<Items>` |
| 控件 / widget / item | `<Item Type="...">`，本版共 34 种 Type（`08-widgets-common.md`） |
| 键盘 / 菜单 | `<Keyboards><Keyboard>` / `<Menus><Menu>`，结构同 Page（Prop+Items） |
| 寄存器 / reg | 工程内 `<Regs><Reg>`（数据寄存器）与设备 `config/sysregs.xml`（系统寄存器） |
| 外观 / LookAndFeel | 按钮类控件的 `Normal` / `Pressed` 状态外观（图像 + 文本 + 字体） |
| 用户数据 / UserData | `OnShow`/`OnHide` 和按钮 Data 的载荷，`Type` ∈ Unk/Bin/Serial/Script/Static |
| 型号 / model | `models/{2d,3d,4d,5d}.xml` 中的 `Model ID`，决定分辨率与级别 |
