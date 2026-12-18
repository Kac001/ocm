# 21 · 已知差异与未验证项（Discrepancies）

> 本文件是 `[D-xx]` 唯一定义处。**凡标注 `[D-xx]` 的内容不得当作已确认事实**；生成时须写入假设/未验证清单。

| ID | 主题 | 现状 | 影响 | 处理 |
|---|---|---|---|---|
| **D-01** | `Animation` / `Touch` 类型 | 在 pcl 的 34 种 Type 中存在，但本版 builder 实测不接受 | 生成会导致编译失败/被忽略 | 只允许 32 类；禁止生成这两种 |
| **D-02** | 页面 `<Bk>` 非纯色形式 | 真实旧工程样本中可见 `<Bk><Image>…</Image></Bk>`；当前 v35 builder 对页面 `Bk` 的 `Image`/`ColorReg`/`ImageReg` 接受度未验证 | 页面背景图/可变背景可能编译失败 | 默认只写 `<Bk><Color>`；使用图片前必须实测编译 |
| **D-03** | `Slider` 完整 XML 结构 | 样本未出现 `Slider`；字段来自 `pcl.dll` Tag 导出（`Bk/Thumb/Ticks/Notification/Touch/Steps/RegPos` 等） | 字段名/嵌套层级可能与原版 XML 不一致 | 生成前用真实工程或 builder 编译验证；默认走简单字段并标注 TBD |
| **D-04** | `LinkBtn` 数据字段 | 真实样本是 `<Link><Ctrl>…</Ctrl><Target>…</Target><Data>…UserData…</Data></Link>`；pcl 导出还出现 `Data1/Data2/Link/DataI` 等 | 字段名混用可能写错位置 | 以样本 `Link/Ctrl/Target/Data` 为准；`Data1/Data2` 标 TBD |
| **D-05** | `LookAndFeel` 细节 | `Effect Class=".solid"`、`Font/Style`（0/1）、`Color` 无 alpha（`0xFFFFFF`）来自样本；其他 `Class`、多状态结构未完整验证 | 外观字段写错可能不生效 | 按样本结构生成；未知 Class/Style 语义标 TBD |
| **D-06** | 动态图 `IDBase` 规则 | `ImageDyn`/`ImageSwipe`/`BitFieldMultiStatusLamp` 按 `IDBase` 连续 ID 取图；具体 ID 偏移与数量规则未系统验证 | 动态图可能取错图/缺图 | 保持 `<Images>` 连续 ID；交付标注需真机核对 |
| **D-07** | 控件字段完整度 | 仅 17 类在样本中出现过完整 XML；其余类型（`Bar`/`Slider`/`BitLamp`/`BitFieldMultiStatusLamp`/`Canvas`/`ImageSwipe`/`KbInput`/`KbLimits`/`QRCode`/`TextScrolling`）字段来自逆向/schema | 可能缺字段或顺序不一致 | 见各控件文档 `STATUS`；生成后必须编译验证 |
| **D-08** | `firmver.exe` USB 读写 | 已定位命令 `0xF014`/`0xF015`（`OCMReadStringW`）；USB 层未接入 | 无法在工具中读取固件版本 | 标 TBD；需真机/USB 抓包验证 |
| **D-09** | `uploader.exe` 工程下载 | 仅走 `CProjUsb`（USB），协议未还原 | 无法通过串口/USB 下载工程 | 标 TBD；不在自动生成承诺内 |
| **D-10** | firmware.exe 后续命令流 | 握手/头/数据帧已实现并有 mock 验证；擦除/写入/校验/重启等后续命令未完全逆向 | 真实烧录可能失败 | 标未实现；需真实设备验证 |
| **D-11** | RUP 真机验证 | 协议帧/流程已实现（`POST /api/firmware/rup` 等），无真机验证 | 资源更新可能因时序/大小限制失败 | 列为真机回归项 |
| **D-12** | 固件/RUP 串口行为 | 无物理串口/OCM 设备，仅 mock | 不能声称可烧录 | 交付必须标注“需真机验证” |
| **D-13** | 页面/控件/ID 上限 | 未系统测试最大页数/控件数/ID 上限/字符串长度 | 大工程可能失败 | 不承诺上限；生成时控制规模 |
| **D-14** | `KbInput`/`KbLimits` 语义 | Type 存在，样本中未出现；与 `Input` 的关系不明确（可能是键盘内部类型/受限输入） | 可能无法在页面中正常使用 | 默认用 `Input`；如需生成需验证 |
| **D-15** | `TextScrolling` 语义 | schema 字段存在但样本未出现；`RegText`/`RegDistance` 编码未验证 | 滚动文本可能不滚动 | 标 TBD；默认用 `Text`/`Input` |
| **D-16** | 图片/字体压缩与格式 | 样本有 BMP/PNG；`JpegQuality` 相关压缩路径未验证；最大尺寸/格式白名单 TBD | 图片可能不显示 | 用样本同格式（BMP/PNG）+ 实际尺寸 |
| **D-17** | `Systems` 寄存器交互 | `sysregs.xml` 与工程 `<Regs>` 地址空间、系统寄存器语义未完全验证 | 自定义地址可能冲突/不生效 | 自定义避开 `0xFF00+`；实测确认 |
| **D-18** | 与 PC 属性面板 100% 一致 | 字段/中文标签/分组仅覆盖已逆向部分（约 70–80%）；部分复合字段待验证 | 不能声称“一模一样” | 所有相关交付必须说明差异范围 |

## 附：文档与事实的等级

| 标识 | 含义 |
|---|---|
| `样本` | 3 个真实 `.ocmprj` 中直接存在，可逐字节对照 |
| `逆向` | exe/dll 逆向 + Wine 实跑（含编译验证） |
| `协议` | 串口/固件协议逆向 + mock 验证 |
| `TBD` | 尚未验证；只能作建议 |
