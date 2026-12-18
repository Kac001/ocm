# 04 · 生成边界：AI 直接写文件，不操控软件

> 本文件明确本分档包的用途与边界，优先级等同于加载规则（`00-index.md`、`03-constraints.md`）。

## 1. 唯一目标

**让 AI 依据本分档包的约束与格式，直接生成 Visual OCM 工程文件。**

- 输入：用户的一句话需求 / 仓库资料 / 设备型号；
- 输出：可直接落到磁盘的工程文件（默认 `project.ocmprj` + `images/` + `config/` + `fonts/` + `README_generated.md`）；
- AI 的“生成动作”就是**读取文档 → 推理 → 写出文本/二进制文件**（含用自身图像生成/绘制能力产出 PNG/BMP 素材），不经过目标工程软件。

## 2. 明确禁止（生成目的下）

AI **不得**为了使生成工作而启动、调用、自动化、驱动或依赖任何软件，包括但不限于：

- Visual OCM 原版程序（`app.exe`、`simulator.exe`、`rup.exe` 等）及其 GUI；
- 编译/量产工具（`builder.exe`、`buildext.dll`、`mfg.exe`、`firmware.exe`、`firmver.exe`、`uploader.exe`）；
- Wine / 虚拟机 / 桌面自动化（xdotool、截图、窗口操控等）；
- Web 版服务、数据库、浏览器 UI、API 调用；
- 任何“先用某软件生成，再拷贝结果”的流程。

文档中出现的原版程序/模块名称（如 builder、mfg、pcl）**只用于说明字段来源、格式兼容性或历史验证结论**，不是操作步骤。看到名称不代表要运行它。

**允许的素材创作**：AI 可以使用自身具备的图像生成工具或程序化绘制库（Pillow/Canvas 等）直接生成 PNG/BMP 图片文件并写入 `images/`（`[C-715]`）；这属于生成工程素材，不属于调用 Visual OCM/builder 等目标软件。

## 3. 默认交付物（不需要任何软件）

```text
<output>/
├── project.ocmprj          # AI 直接写出的 XML
├── images/                 # 默认必须有图片：AI 生成/绘制或取 assets/themes，并登记 <Images>（[C-710]）
├── config/
│   ├── initparams.xml      # 必须从仓库 assets/config/ 复制
│   └── sysregs.xml         # 必须从仓库 assets/config/ 复制
├── fonts/                  # 必须从仓库 assets/fonts/ 复制（fonts.xml + *.bin）
├── output/                 # 必须保留的空目录（原版编译写入 project.ocmbin）
└── README_generated.md     # 假设、清单、未验证项
```

`output/` 即使为空也**必须存在**：原版编译会向 `output/project.ocmbin` 写入，目录缺失会报“创建输出文件失败，系统找不到指定的路径”。AI 不运行编译器。

### 3.1 zip 打包规则

- 必须把 `output/` 作为目录项写入 zip（空目录也不能丢）；或者放一个占位文件（如 `output/.keep`），保证解压后 `output/` 存在。
- 非 ASCII 文件名必须在 zip 中设置 UTF-8 标志，建议 `preview/` 等文件名用 ASCII（如 `page0_home.png`），避免 GBK 未标记造成乱码。
- 默认只打包标准工程目录 + `README_generated.md`，不包含 `tools/`、`preview/` 等非工程内容（`[C-808]`、`[C-809]`）。

## 4. 可选二进制产物

- `.ocmmfg` 格式已整理（`13-binary-formats.md`），AI **可直接写文件**（但需要先有 `.ocmbin` 的段数据）。
- `.ocmbin` 目前只掌握了头/段表等部分结构；**不承诺 AI 可完整生成**。若用户要求生成，必须明确标注 TBD 与未验证项，禁止调用原版 builder 来“补齐”。
- 固件 `.ocmfw` 为“0x100 头 + 原始固件”的简单容器（`14-protocol-reference.md`），AI 可直接生成；串口下载/烧录不在生成范围内。

## 5. 允许的辅助行为（不涉及操控软件）

- 读取文档、仓库文本、图片尺寸/格式信息，以及仓库自带的 `assets/fonts/`、`assets/config/`、`assets/themes/` 资源；
- 解析/校验 AI 自己写出的 XML（例如按 `schema/ocmprj.xsd` 或 `ocm-knowledge.json` 自检）；
- 使用自身图像生成/绘制能力直接产出图片（PNG/BMP）并写入 `images/`；
- 用纯阅读方式检查图片是否存在、字体 ID 是否在 `fonts.xml` 中、`output/` 空目录是否保留；
- 输出文件内容让用户自行保存（若 AI 无文件写入能力）。

## 6. 验证与责任边界

- AI 交付前做“文档一致性自检”（型号存在、Type 合法、ID 唯一、引用存在、字段顺序正确），并在 `README_generated.md` 写明假设与未验证项；
- “能否在原版软件打开/编译/上真机”由用户侧人工验证；本包不要求 AI 运行任何原版软件；
- `tools/` 下的脚本仅用于**维护本分档包本身**（重新生成控件文档/校验文档一致性），不是工程生成器，也不需要被运行来生成工程。
