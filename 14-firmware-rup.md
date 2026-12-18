# 14 · 固件（.ocmfw / firmware.exe）与 RUP

> 约束见 `03-constraints.md`（`[C-90x]`）。**全部串口/固件流程未真机验证**（`[C-906]`）。

## 1. `.ocmfw` 文件格式（已验证）

样本：`HL050_v3109f_bdcm_v12_20251105-5D调光.ocmfw`（476432 字节，型号 `OCM800480T500-5D`），解析后重新生成与原始**逐字节一致**。

```text
+0x000  0x100 字节头
        +0x00  "OCM.FWU\0"（8 字节）
        +0x08  u32 firmwareSize（小端；= 总长度 - 0x100）
        +0x0c  16 字节固件 MD5（对 +0x100 起的固件数据计算）
        +0x1c  型号 ASCII（0x48 字节区域，零填充；写入 ≤0x47 字符 + NUL）
        +0x80  备注 ASCII/latin1（0x80 字节区域，零填充；写入 ≤0x7F 字节 + NUL）
+0x100  原始固件数据（长度 = firmwareSize）
```

- 解析校验：magic、`firmwareSize == len-0x100`、MD5 匹配。
- 生成：按上表写头 + 原始固件。

## 2. firmware.exe

- 命令行：仅接受 `/admin` 开关进入 `.ocmfw` 生成模式；正常模式通过 COM/USB（`CProjUsb`，VID `0x0ADC` / PID `0x0021`）升级。
- 串口升级帧：

| 阶段 | 发送 | 期待 |
|---|---|---|
| 握手 | `A5 5A 00 09 80 FF 00` + ASCII `"update"` | `C3 3C A5 5A` |
| 固件头 | `A5 5A 3C C3` + `size_be32` + `crc32_be32` | `0xFC` |
| 数据 | 固件数据块 | 每块 `0xFC` |

- 擦除/写入/校验/重启等后续命令流**尚未完成逆向 → 未实现**（`D-10`）。

## 3. RUP（资源更新协议）

详见 `06-protocol.md` 第 4 节：帧 `A5 5A | len_be16 | payload | crc16_be`，CRC16 Modbus，CRC32 大端；握手/窗口/写请求/数据块/完成流程已实现，未真机验证（`D-11`）。

## 4. firmver.exe / uploader.exe（未完成）

- `firmver.exe`：通过 `CProjUsb`（`OCMReadStringW`）读取固件版本，已定位命令 `0xF014` / `0xF015`；USB 读写层未接入（`D-08`）。
- `uploader.exe` + `uploadext.dll`：工程下载仅走 USB（`CProjUsb`），协议未还原（`D-09`）。

## 5. 生成/交付时必须说明

1. `.ocmfw` 可纯文件生成并已与样本逐字节对拍；
2. 串口升级/RUP 仅实现协议层并有 mock 验证，**无真机验证**；
3. USB 相关功能不可声称可用；
4. 真机回归项见 `06-protocol.md` 第 7 节。
