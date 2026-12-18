# Visual OCM 工程生成文档包（`.ocmprj`）

> 版本：1.0.0 ｜ 对应套件：`visual_ocm_release_v35(2025_01_07)`（工程格式 `VerMajor="3" VerMinor="5"`）
> 归属：**独立文档包**，与 Web 版工程（`web_rebuild`）完全分离。
> **用途：让 AI 直接生成 Visual OCM 工程文件，不操控任何软件。**

## 唯一目标

让 AI 依据本包的**约束文件**，从「一句话需求 + 仓库资料 + 设备型号」直接写出可被原版 Visual OCM 打开（并由用户自行决定是否编译）的工程文件。

**AI 只做三件事：读文档 → 按约束推理/组装 → 写出文件。**
不启动、不调用、不自动化任何软件（Visual OCM、builder、mfg、firmware、Web 服务、Wine/GUI/CLI 等）。详见 `04-generation-scope.md`。

## 生成流程

1. **先读约束**：任何写入前必须加载 `00-index.md` 与 `03-constraints.md`；边界见 `04-generation-scope.md`。
2. **需求不清先引导**：按 `02-clarify.md` 向用户确认必问项，或走默认模板并输出假设清单。
3. **按类型写控件**：查 `09-widgets/` 对应控件文档，字段必须来自已记录字段；**参数/交互控件必须是真实控件，不能用图片代替**（`[C-712]`）。
3a. **按层级排序**：`<Items>` 先写前景（交互控件/文字），后写背景（形状/全屏背景图），全屏背景图必须最后（`[C-520]`–`[C-523]`、`07-screens.md` §3.1）；可用 `tools/check_zorder.py <工程目录>`、`tools/check_align.py <工程目录>` 与 `tools/check_refs.py <工程目录>` 审计。
4. **生成/选取图片**：没有图片素材时按 `10-images-fonts.md` 生成（图像生成/程序化绘制）或取 `assets/themes/`，并登记 `<Images>`（`[C-710]`–`[C-715]`）。
5. **自检**：用 `schema/*.schema.json`、`schema/ocmprj.xsd` 与 `ocm-knowledge.json` 校验型号、类型、字段、ID、寄存器、图片；全部由 AI 读文件完成。
6. **交付文件**：默认输出工程源文件包 + `README_generated.md`，无需任何目标工程软件。

> 可选二进制产物（`.ocmbin`/`.ocmmfg`）只能由 AI **直接按格式写文件**；不通过运行原版软件生成，格式未明确处必须标 TBD（见 `13-binary-formats.md`）。

## 目录

| 文件 | 内容 |
|---|---|
| `00-index.md` | **入口**：加载规则、文档地图、事实来源优先级 |
| `01-file-format.md` | `.ocmprj` XML 格式、编码、颜色/布尔/空元素规范 |
| `02-clarify.md` | 模糊需求引导（必问项、可默认项、草案模式） |
| `03-constraints.md` | **★ 全局约束唯一事实源 `[C-xxx]`**，写入前必读 |
| `04-generation-scope.md` | **生成边界：AI 直接写文件，不操控软件** |
| `05-project.md` | 工程 Settings、型号选择/转换、目录结构 |
| `06-protocol.md` | 串口/OCM 帧、RUP、固件帧、寄存器约定（格式参考） |
| `07-screens.md` | 页面、事件、菜单、键盘结构 |
| `08-widgets-common.md` | 34 类 Type 总表、公共字段、外观结构、寄存器绑定 |
| `09-widgets/` | 按家族拆分的逐控件字段文档（含 XML 顺序与示例） |
| `10-images-fonts.md` | 图片库、字体、主题/键盘库资源 |
| `11-events-userdata.md` | 用户数据（Bin/Serial/Script/Static）与 OnShow/OnHide |
| `12-keyboards-menus.md` | 键盘/菜单 ID 与子控件 |
| `13-binary-formats.md` | 可选二进制文件格式参考（`.ocmbin` / `.ocmmfg`，默认不生成） |
| `14-protocol-reference.md` | 固件文件/协议格式参考（非操作指南、非生成步骤） |
| `20-template-schema.md` | 属性模板契约（字段元数据约定） |
| `21-discrepancies.md` | `[D-xx]` 已知差异/未验证项，禁止当事实使用 |
| `assets/fonts/` | **默认字库**：`fonts.xml` + 16 个 `.bin`（生成工程时复制到 `fonts/`） |
| `assets/config/` | **默认设备配置**：`initparams.xml` + `sysregs.xml`（复制到 `config/`） |
| `assets/themes/` | **主题素材库**：65 张 PNG（按钮/滑块/指针/背景素材），作为图片兜底 |
| `schema/` | 机器可校验 Schema（工程结构、模板项、知识文件） |
| `ocm-knowledge.json` | 机器可读知识：57 型号、34 类型、字段、枚举、约束 ID |
| `tools/` | 维护/审计脚本（`check_zorder.py` 层级、`check_align.py` 对齐、`check_refs.py` 编译语义；其余仅维护文档包），不是工程生成器 |

## 事实来源与可信度

- **实测样本**：`T500-5D`（82 页 / 3352 控件，`OCM800480T500-5D`）、金鹏 `OCM320240T350-5D`（20 页）、多参数监护仪 `OCM480272T430-5D`（54 页）的真实 `project.ocmprj` / `config/` / `fonts/` / `images/`。
- **套件文件**：`models/{2d,3d,4d,5d}.xml`（57 型号）、`keyboards_pinyin/`、`fonts/`、`doc/`。
- **历史逆向/验证结论**：用于字段、格式与兼容性说明（`.ocmmfg`、宿主协议、固件/RUP 帧等），**不代表生成时需要运行任何软件**。
- **未验证项**：凡标注 `TBD` 或 `[D-xx]` 的内容**不得**当作已确认约束使用。

## 最小生成清单（默认，不含二进制）

```text
<output>/
├── project.ocmprj          # 必需（C-201 / C-204）
├── images/                 # 必需；默认至少 1 张图片并登记 <Images>（[C-710]）
├── config/initparams.xml   # 必需：从 assets/config/ 复制
├── config/sysregs.xml      # 必需：从 assets/config/ 复制
├── fonts/                  # 必需：从 assets/fonts/ 复制（fonts.xml + *.bin）
├── output/                 # 必需：空目录（原版编译写入 project.ocmbin）
└── README_generated.md     # 假设、清单、未验证项
```

> 生成后必须附带 `README_generated.md`：写明需求、型号、页面/寄存器/控件清单、**假设**、**未验证项**、所用约束版本（见 `02-clarify.md` 与 `[C-106]`）。

## 仓库自带资源

```text
assets/
├── config/
│   ├── initparams.xml   # 默认设备参数（T500-5D 样本）
│   ├── sysregs.xml      # 系统寄存器 0xFF00–0xFF19（26 个）
│   └── SHA256SUMS
├── themes/              # 65 张主题 PNG（图片兜底，[C-711]）
└── fonts/
    ├── fonts.xml        # 默认 15 个字体（ID 0–6、10–17；默认 Checked 15/16/17）
    ├── *.bin            # 16 个点阵字体文件（含未注册的 gb2312_24x24.bin）
    └── SHA256SUMS
```

生成工程时必须把 `assets/fonts/*` 复制到 `<project>/fonts/`、`assets/config/*.xml` 复制到 `<project>/config/`，并创建空目录 `output/`（`[C-707]`、`[C-807]`、`[C-801]`）。
