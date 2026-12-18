# 默认设备配置（assets/config）

来源：真实样本工程 `T500-5D`（`OCM800480T500-5D`）的 `config/`，作为生成工程时的默认配置模板。

## 文件

- `initparams.xml`：`<Doc Schema="44">`，含 Power / Screen / Touch / Sound / Comm / CurveBuf 全部字段（CurveBuf `780,780,780,780,476,476,476,476`）。
- `sysregs.xml`：系统寄存器 `0xFF00–0xFF19` 共 26 个（`65280–65305`），与样本一致。

## 用法

生成工程时直接把本目录的 `initparams.xml` 与 `sysregs.xml` 复制到 `<project>/config/`（见 `[C-807]`）。

> 注意：该默认模板来自 `OCM800480T500-5D` 样本。其他型号（如 480×272）的 `CurveBuf` 与系统寄存器数量可能不同（参考 `monitor` 样本为 16 个系统寄存器、CurveBuf 全 1024），跨型号生成时需按型号确认并在 `README_generated.md` 标注。
