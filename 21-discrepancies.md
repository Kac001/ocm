# 21 · 已知差异与未验证项（Discrepancies）

> 本文件是 `[D-xx]` 唯一定义处。**凡标注 `[D-xx]` 的内容不得当作已确认事实**；生成时须写入假设/未验证清单。

| ID | 主题 | 现状 | 影响 | 处理 |
|---|---|---|---|---|
| **D-01** | `Animation` / `Touch` 类型 | 在 34 种 Type 中存在，但本版原版程序实测不接受 | 生成后可能打开/编译失败或被忽略 | 只允许 32 类；禁止生成这两种 |
| **D-02** | 页面 `<Bk>` 非纯色形式 | 真实旧工程样本中可见 `<Bk><Image>…</Image></Bk>`；本版对页面 `Bk` 的 `Image`/`ColorReg`/`ImageReg` 兼容性未验证 | 页面背景图/可变背景可能不被接受 | 默认只写 `<Bk><Color>`；使用图片前需用户侧实测 |
| **D-03** | `Slider` 完整 XML 结构 | 样本未出现 `Slider`；字段来自 `pcl.dll` Tag 导出（`Bk/Thumb/Ticks/Notification/Touch/Steps/RegPos` 等） | 字段名/嵌套层级可能与原版 XML 不一致 | 需真实工程样本核对；默认走简单字段并标注 TBD，由用户侧验证 |
| **D-04** | `LinkBtn` 数据字段 | 真实样本是 `<Link><Ctrl>…</Ctrl><Target>…</Target><Data>…UserData…</Data></Link>`；pcl 导出还出现 `Data1/Data2/Link/DataI` 等 | 字段名混用可能写错位置 | 以样本 `Link/Ctrl/Target/Data` 为准；`Data1/Data2` 标 TBD |
| **D-05** | `LookAndFeel` 细节 | `Effect Class=".solid"`、`Font/Style`（0/1）、`Color` 无 alpha（`0xFFFFFF`）来自样本；其他 `Class`、多状态结构未完整验证 | 外观字段写错可能不生效 | 按样本结构生成；未知 Class/Style 语义标 TBD |
| **D-06** | 动态图 `IDBase` 规则 | `ImageDyn`/`ImageSwipe`/`BitFieldMultiStatusLamp` 按 `IDBase` 连续 ID 取图；具体 ID 偏移与数量规则未系统验证 | 动态图可能取错图/缺图 | 保持 `<Images>` 连续 ID；交付标注需真机核对 |
| **D-07** | 控件字段完整度 | 24 类在样本中出现过完整 XML；其余类型（`Bar`/`Slider`/`BitLamp`/`BitFieldMultiStatusLamp`/`Canvas`/`ImageSwipe`/`QRCode`/`TextScrolling`）字段来自逆向/schema | 可能缺字段或顺序不一致 | 见各控件文档 `STATUS`；交付标未验证，由用户侧验证 |
| **D-08** | 固件版本读取命令 | 已定位命令 `0xF014`/`0xF015`（`OCMReadStringW`）；USB 读写协议未完整还原 | 无法生成版本读取指令 | 标 TBD；需真机/USB 抓包验证 |
| **D-09** | USB 工程下载协议 | 仅走 `CProjUsb`（USB），协议未还原 | 无法生成 USB 下载指令 | 标 TBD；不在生成承诺内 |
| **D-10** | 固件升级后续命令 | 握手/头/数据帧已记录；擦除/写入/校验/重启等后续命令未完全逆向 | 无法生成完整烧录序列 | 标 TBD；仅作数据格式参考；需真实设备验证 |
| **D-11** | RUP 真机验证 | 协议帧/流程已记录，无真机验证 | 资源更新可能因时序/大小限制失败 | 仅作格式参考；列为需用户验证项 |
| **D-12** | 固件/RUP 串口行为 | 无物理串口/OCM 设备，仅 mock | 不能声称可烧录 | 交付必须标注“需真机验证” |
| **D-13** | 页面/控件/ID 上限 | 未系统测试最大页数/控件数/ID 上限/字符串长度 | 大工程可能失败 | 不承诺上限；生成时控制规模 |
| **D-14** | `KbInput`/`KbLimits` 语义 | 样本中仅出现在键盘 `Items` 内（键盘内部 UI 控件），未出现在页面；与 `Input` 关系需区分 | 在页面中当作普通输入框使用可能无效 | 页面输入用 `Input`；`KbInput`/`KbLimits` 仅按样本用于键盘内部 |
| **D-15** | `TextScrolling` 语义 | schema 字段存在但样本未出现；`RegText`/`RegDistance` 编码未验证 | 滚动文本可能不滚动 | 标 TBD；默认用 `Text`/`Input` |
| **D-16** | 图片/字体压缩与格式 | 样本有 BMP/PNG；`JpegQuality` 相关压缩路径未验证；最大尺寸/格式白名单 TBD | 图片可能不显示 | 用样本同格式（BMP/PNG）+ 实际尺寸 |
| **D-17** | `Systems` 寄存器交互 | `sysregs.xml` 与工程 `<Regs>` 地址空间、系统寄存器语义未完全验证 | 自定义地址可能冲突/不生效 | 自定义避开 `0xFF00+`；实测确认 |
| **D-18** | 与 PC 属性面板 100% 一致 | 字段/中文标签/分组仅覆盖已逆向部分（约 70–80%）；部分复合字段待验证 | 不能声称“一模一样” | 所有相关交付必须说明差异范围 |
| **D-19** | 纯文本 LookAndFeel 在演示模式不显示 | `LookAndFeel/*/Text` 在没有同状态 `Image` 时：编辑模式显示、演示/设备模式不显示；已用 Simulator 实测（入口页按钮） | 按钮文字在演示模式消失 | `[C-524]`：改用独立 `Text`（位图字体），或为 Normal/Pressed 提供 `LookAndFeel/*/Image` |

## 附：文档与事实的等级

| 标识 | 含义 |
|---|---|
| `样本` | 3 个真实 `.ocmprj` 中直接存在，可逐字节对照 |
| `逆向` | exe/dll 逆向 + 历史环境实测（仅供参考，不是生成步骤） |
| `协议` | 串口/固件协议逆向 + mock 验证 |
| `TBD` | 尚未验证；只能作建议 |
