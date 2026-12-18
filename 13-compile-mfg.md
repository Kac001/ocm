# 13 · 编译与量产（builder / .ocmbin / .ocmmfg）

> 约束见 `03-constraints.md`（`[C-80x]`）。以下来自原版 v35 套件逆向与 Wine 实测（`builder.exe`、`buildext.dll`、`mfg.exe`）。

## 1. 工程目录要求

```text
<project>/
├── project.ocmprj
├── config/initparams.xml
├── config/sysregs.xml
├── fonts/fonts.xml + *.bin
├── images/                     # 可为空目录
└── output/                     # 必须存在（可空）
```

缺 `output/` 或配置文件会导致编译失败（`[C-801]`）。

## 2. builder.exe 宿主协议（可脱离 GUI 驱动）

命令行：`builder.exe <共享内存段名>`（`argc` 必须为 2，否则返回 `-1`）。

### 2.1 参数块（命名共享内存，非文件）

| 偏移 | 类型 | 内容 |
|---|---|---|
| `+0x00` | u32 | magic `0x70703332` |
| `+0x04` | u32 | total_size |
| `+0x08` | u32 | count |
| `+0x0c` | u32 | entries_offset |
| `+0x10` | wchar_t[] | 可选事件名（UTF-16，可空） |
| entries | 每项 0x18 | 见下 |

条目（0x18 字节）：`+0 名字长(字符)`、`+4 名字偏移(相对 base 的 UTF-16)`、`+8 值长`、`+0xc 类型`、`+0x10 值(内联或偏移)`、`+0x14 值2`。

类型：`1 bool`、`2 WORD`、`3 DWORD`、`4 2×DWORD`、`5 DWORD`、`6 byte`、`7 WORD`、`8 DWORD`、`9 2×DWORD`、`a/b DWORD`、`c double`、`d/e 宽字符串(指针=base+offset)`、`f 带长度字符串`。

必需键：
- `Xchg`：消息共享内存段名
- `Module`：扩展 DLL，如 `buildext.dll`
- `Project`：`.ocmprj` 路径

### 2.2 消息块

- magic `0x78636867`
- `+0x04 total_size`（> 0x220）
- `+0x08 capacity`、`+0x0c used`
- `+0x14 wchar_t[] Mutex 名` → `OpenMutexW(EVENT_ALL_ACCESS)`（注意：是 Mutex 不是 Event）
- `+0x21c` 起 UTF-16 环形消息缓冲

### 2.3 执行

1. `LoadLibraryW(Module)` → `GetProcAddress("CreateBuilderExtObject")`
2. 调用对象 `vtable+8(ctx)` 执行编译
3. 输出 `output/<工程名>.ocmbin`（与 `.ocmmfg` 由 mfg 步骤/工具生成）

### 2.4 Wine 环境

- 需要 Xvfb（headless 可用 `127.0.0.1:99`）或真实桌面；
- `xmllite` 的 `SetProperty(RandomAccess)` 在旧 Wine 未实现会导致 XML 加载失败；实测已通过补丁/或更新 wine 前缀解决（环境差异，非格式问题）；
- Wine 前缀注册表需完整（`wineboot -u`），否则 GDI+ 解码 PNG 失败；
- 中文文件名按 GBK/UTF-8 读取需注意（zip 解包）。

## 3. `.ocmbin` 结构（观察/校验）

- `+0x00` magic：`"$PRJBIN$"`（8 字节）
- `+0x08` 16 字节：每次构建变化（时间/随机）
- `+0x18` `0x2a8`；`+0x1c` 段数（例 9）；`+0x20` 某偏移（例 `0xc07ea`）
- `+0x40`、`+0x88`：UTF-16 型号名；`+0x108`：UTF-16 日期字符串
- `+0x400` 起：8 字节字段记录表
- 段描述符表（用于 mfg）：每项 `0x18` 字节

```text
[type u32][0][size u32][0][offset u32][0]   // type 0..8 → mfg 段类型 1..9
```

- 数据区为像素/资源等段；`.ocmmfg` 直接取对应段原始切片。

## 4. `.ocmmfg` 量产文件格式（已验证逐字节一致）

### 4.1 头（0x168 字节）

| 偏移 | 内容 |
|---|---|
| `+0x00` | `4F 43 4D 00 4D 46 47 00`（`OCM\0MFG\0`） |
| `+0x08` | u32 `0x168` |
| `+0x10` | 型号 ASCII（64 字节零填充） |
| `+0x158` | 日期 ASCII（8 字节零填充，如 `20250107`） |
| `+0x58` | 9 条 16 字节记录 |

每条记录（16 字节）：

```text
+0 type u16 | +4 crc_lo u16 | +6 off_hi u16 | +8 size_lo u16
+10 off_lo u16 | +12 crc_hi u16 | +14 size_hi u16
offset = off_lo | (off_hi << 16)
size   = size_lo | (size_hi << 16)
crc    = 标准 CRC32（IEEE）
```

### 4.2 数据区

- 按 type 1..9 顺序存放对应段的原始切片（无加密）；
- 每段起始偏移：`offset = 上一段结束偏移; offset += offset & 0x1ff`（补零对齐）；首段因此从 `0x2d0` 开始；
- 末段结束即 EOF。

### 4.3 生成方式

- 原版 `mfg.exe` 为 GUI 工具；
- 可使用等价实现（Web 版 `server/services/ocmmfg.js` 已验证与 mfg.exe golden 逐字节一致）或按本节自行实现；
- 也可在 Wine 下运行：`wine mfg.exe 'z:\path\project.ocmbin'`（GUI，需要显示环境）。

## 5. 编译成功判据

- builder 退出状态/日志无错误；
- `output/<工程名>.ocmbin` 存在且以 `$PRJBIN$` 开头；
- 不要求与上次构建逐字节一致（`[C-805]`）；
- 若生成 `.ocmmfg`，检查 magic、9 条记录、CRC32 与对齐。

## 6. 已知限制

- 编译依赖原版 `builder.exe`/`buildext.dll` 及 Wine/Windows，**不是纯文件步骤**；
- 未在纯 Linux 原生环境验证（必须 Wine）；
- `output` 文件名/日期字段与 builder 版本有关，**TBD**（按实际输出记录）。
