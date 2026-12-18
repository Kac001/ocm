# 默认字库（assets/fonts）

来源：原版套件 `visual_ocm_release_v35(2025_01_07)/fonts/` 的默认字库，字段格式对齐真实工程 `fonts/fonts.xml`。

## 文件

- `fonts.xml`：默认字库配置，注册 **15** 个字体（ID `0–6`、`10–17`）；`Checked=true` 默认给 `15`、`16`、`17`（`gbk_16x16`、`gbk_24x24`、`gbk_32x32`）。
- `*.bin`：16 个字体点阵文件；其中 `gb2312_24x24.bin` 在原版 `fonts.xml` 中未注册，但保留以与套件一致。
- `SHA256SUMS`：文件校验和。

## 用法（AI 直接复制文件）

生成工程时，把本目录的 `fonts.xml` 和全部 `*.bin` 复制到 `<project>/fonts/`（`README.md`/`SHA256SUMS` 无需复制）。

```text
<project>/fonts/
├── fonts.xml
├── ascii_8x12.bin ... ascii_led_32x32.bin
├── gb2312_16x16.bin ... gb2312_64x64.bin
└── gbk_12x12.bin ... gbk_32x32.bin
```

即使工程没有文本控件，也必须带 `fonts/fonts.xml` 与默认 `.bin`（见 `[C-801]`、`[C-707]`）。

## 字体表

| ID | Name | Type | Height | 默认 Checked | SBCFile | MBCFile |
|---|---|---|---|---|---|---|
| 0 | ascii_8x12 | cp1252 | 12 | false | ascii_8x12.bin | - |
| 1 | ascii_8x16 | cp1252 | 16 | false | ascii_8x16.bin | - |
| 2 | ascii_12x24 | cp1252 | 24 | false | ascii_12x24.bin | - |
| 3 | ascii_16x32 | cp1252 | 32 | false | ascii_16x32.bin | - |
| 4 | ascii_24x48 | cp1252 | 48 | false | ascii_24x48.bin | - |
| 5 | ascii_32x64 | cp1252 | 64 | false | ascii_32x64.bin | - |
| 6 | ascii_led_32x32 | cp1252 | 32 | false | ascii_led_32x32.bin | - |
| 10 | gb2312_16x16 | gb2312 | 16 | false | ascii_8x16.bin | gb2312_16x16.bin |
| 11 | gb2312_32x32 | gb2312 | 32 | false | ascii_16x32.bin | gb2312_32x32.bin |
| 12 | gb2312_48x48 | gb2312 | 48 | false | ascii_24x48.bin | gb2312_48x48.bin |
| 13 | gb2312_64x64 | gb2312 | 64 | false | ascii_32x64.bin | gb2312_64x64.bin |
| 14 | gbk_12x12 | gbk | 12 | false | ascii_8x12.bin | gbk_12x12.bin |
| 15 | gbk_16x16 | gbk | 16 | true | ascii_8x16.bin | gbk_16x16.bin |
| 16 | gbk_24x24 | gbk | 24 | true | ascii_12x24.bin | gbk_24x24.bin |
| 17 | gbk_32x32 | gbk | 32 | true | ascii_16x32.bin | gbk_32x32.bin |
