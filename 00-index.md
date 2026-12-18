# 00 · 入口与加载规则

> 本文件是文档包入口。**任何生成/写入 `.ocmprj` 或相关文件的操作，必须先加载本文件与 `03-constraints.md`。**
> 本文件不复述约束数值；约束仅在 `03-constraints.md` 定义 `[C-xxx]`，差异/未验证项仅在 `21-discrepancies.md` 定义 `[D-xx]`。

## 1. 强制加载顺序

```text
1) 00-index.md        ← 当前文件（加载规则 + 路由）
2) 03-constraints.md  ← 全局约束唯一事实源（必须读完）
3) 02-clarify.md      ← 需求不完整/模糊时加载（先澄清再生成）
4) 01-file-format.md  ← 写 XML 前
5) 05-project.md + 07-screens.md + 08-widgets-common.md  ← 组装工程前
6) 09-widgets/<家族>.md  ← 仅加载实际使用的控件类型
7) 06-protocol.md / 11-events-userdata.md / 12-keyboards-menus.md / 10-images-fonts.md  ← 按需
8) 13-compile-mfg.md / 14-firmware-rup.md  ← 仅当需要编译/量产/固件时
9) 20-template-schema.md  ← 需要生成属性模板/表单元数据时
10) 21-discrepancies.md   ← 涉及 TBD 字段/协议/版本差异时必读
```

## 2. 文档地图

| 主题 | 文档 | 何时读 |
|---|---|---|
| 格式/编码/XML 规范 | `01-file-format.md` | 生成/修改 XML |
| 需求澄清 | `02-clarify.md` | 用户需求模糊或信息缺失 |
| 约束（唯一事实源） | `03-constraints.md` | **每次生成前必读** |
| 工程/型号/Settings | `05-project.md` | 建工程、选型号、换型号 |
| 通信/寄存器 | `06-protocol.md` | 寄存器、串口指令、升级 |
| 页面/菜单/键盘 | `07-screens.md` | 页面结构与页面事件 |
| 控件公共规则 | `08-widgets-common.md` | 任何控件 |
| 单控件字段 | `09-widgets/f*.md` | 使用某类型控件 |
| 图片/字体 | `10-images-fonts.md` | 引用图片/配置字库 |
| 用户数据/事件 | `11-events-userdata.md` | OnShow/OnHide、按钮 Data |
| 键盘/菜单 | `12-keyboards-menus.md` | 键盘/菜单页 |
| 编译/量产 | `13-compile-mfg.md` | 输出 `.ocmbin` / `.ocmmfg` |
| 固件/RUP | `14-firmware-rup.md` | 固件包、串口升级、资源更新 |
| 属性模板 | `20-template-schema.md` | 生成模板/表单/元数据 |
| 已知差异 | `21-discrepancies.md` | 任何标注 `TBD`/`[D-xx]` 的场景 |

## 3. 约束引用规则

- `[C-xxx]` 只在 `03-constraints.md` 定义数值/规则；其他文档只引用编号，不复述具体数值。
- `[D-xx]` 只在 `21-discrepancies.md` 定义。
- 发现文档冲突时：**03 > 其他主题文档 > 示例**；并记录为 `[D-xx]` 待修正。
- 不得凭印象编造字段/枚举/范围；未在文档与样本中出现的字段，必须标 `TBD` 并写入输出假设。

## 4. 生成前的自检（Gate）

1. 是否已确认设备型号？未确认 → 加载 `02-clarify.md`，不得直接写文件。
2. 是否已读取 `03-constraints.md`？参数 > 3 个或含控件/寄存器 → 必读。
3. 是否加载了所有用到控件类型的 `09-widgets/` 文档？
4. 是否检查 `21-discrepancies.md` 中与当前版本/控件相关项？
5. 生成后是否运行机器校验（`schema/ocmprj.schema.json` + `ocm-knowledge.json`）？
6. 交付是否包含假设清单与未验证项（`[C-106]`）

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
