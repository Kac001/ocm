# Visual OCM 工程生成文档包（`.ocmprj`）

> 版本：1.0.0 ｜ 对应套件：`visual_ocm_release_v35(2025_01_07)`（工程格式 `VerMajor="3" VerMinor="5"`）
> 归属：**独立文档包**，与 Web 版工程（`web_rebuild`）完全分离，不依赖 Web 服务、浏览器、数据库或 Node 运行时。
> 用途：让 Agent / 开发者依据**约束文件**从零生成可被原版 Visual OCM 打开（并可按需编译）的工程文件。

## 这个文档包解决什么问题

把「一句话需求 + 仓库资料 + 设备型号 → 工程文件」变成可复现的流程：

1. **先读约束**：任何写入前必须加载 `00-index.md` 与 `03-constraints.md`；
2. **需求不清先引导**：按 `02-clarify.md` 向用户确认必问项，或走默认模板并输出假设清单；
3. **按类型写控件**：查 `09-widgets/` 对应控件文档，字段必须来自已记录字段；
4. **机器校验**：用 `schema/*.schema.json` 与 `ocm-knowledge.json` 校验型号、类型、字段、ID、寄存器、图片；
5. **可选编译**：按 `13-compile-mfg.md` 调用原版 `builder.exe`（需要 Wine 或 Windows）得到 `.ocmbin`，可选生成 `.ocmmfg`。

## 目录

| 文件 | 内容 |
|---|---|
| `00-index.md` | **入口**：加载规则、文档地图、事实来源优先级 |
| `01-file-format.md` | `.ocmprj` XML 格式、编码、颜色/布尔/空元素规范 |
| `02-clarify.md` | 模糊需求引导（必问项、可默认项、草案模式） |
| `03-constraints.md` | **★ 全局约束唯一事实源 `[C-xxx]`**，写入前必读 |
| `05-project.md` | 工程 Settings、型号选择/转换、目录结构 |
| `06-protocol.md` | 串口/OCM 帧、RUP、固件升级、寄存器地址约定 |
| `07-screens.md` | 页面、事件、菜单、键盘结构 |
| `08-widgets-common.md` | 34 类 Type 总表、公共字段、外观结构、寄存器绑定 |
| `09-widgets/` | 按家族拆分的逐控件字段文档（含 XML 顺序与示例） |
| `10-images-fonts.md` | 图片库、字体、主题/键盘库资源 |
| `11-events-userdata.md` | 用户数据（Bin/Serial/Script/Static）与 OnShow/OnHide |
| `12-keyboards-menus.md` | 键盘/菜单 ID 与子控件 |
| `13-compile-mfg.md` | builder 宿主协议、`.ocmbin` 头、`.ocmmfg` 格式与对齐规则 |
| `14-firmware-rup.md` | `.ocmfw` 头、firmware.exe 串口帧、RUP 协议 |
| `20-template-schema.md` | 属性模板契约（字段元数据约定） |
| `21-discrepancies.md` | `[D-xx]` 已知差异/未验证项，禁止当事实使用 |
| `schema/` | 机器可校验 Schema（工程结构、模板项、知识文件） |
| `ocm-knowledge.json` | 机器可读知识：57 型号、34 类型、字段、枚举、约束 ID |
| `tools/` | 文档/知识一致性检查脚本（无第三方依赖） |

## 事实来源与可信度

- **实测样本**：`T500-5D`（82 页 / 3352 控件，`OCM800480T500-5D`）、金鹏 `OCM320240T350-5D`（20 页）、多参数监护仪 `OCM480272T430-5D`（54 页）的真实 `project.ocmprj` / `config/` / `fonts/` / `images/`。
- **套件文件**：`models/{2d,3d,4d,5d}.xml`（57 型号）、`keyboards_pinyin/`、`fonts/`、`doc/`。
- **逆向结论**：`builder.exe`/`buildext.dll` 宿主协议、`mfg.exe` 输出（已与 golden 逐字节对拍）、`firmware.exe`/`rup.exe` 协议（部分需真机回归）。
- **未验证项**：凡标注 `TBD` 或 `[D-xx]` 的内容**不得**当作已确认约束使用。

## 最小生成清单

```text
<output>/
├── project.ocmprj          # 必需（C-201 / C-204）
├── images/                 # 必需；如有图片资源
├── config/initparams.xml   # 必需（编译需要）
├── config/sysregs.xml      # 必需（编译需要）
├── fonts/                  # 必需（fonts.xml + *.bin，编译需要）
└── output/                 # 编译时必需（可空目录）
```

> 生成后必须附带 `README_generated.md`：写明需求、型号、页面/寄存器/控件清单、**假设**、**未验证项**、所用约束版本（见 `02-clarify.md` 与 `[C-106]`）。
