# 06 · 协议与寄存器

> 先读 `03-constraints.md`（`[C-60x]`、`[C-90x]`）。协议细节来自 `helper.ocmfav`、`rup.exe`、`firmware.exe`、`firmver.exe` 逆向与样本；**真机行为未验证**（`[C-906]`）。

## 1. 寄存器模型

### 1.1 工程寄存器（`<Regs>`）

```xml
<Reg>
  <Addr>257</Addr>
  <Name>测试电压显示文本6位</Name>
  <Comment />
  <Readable>true</Readable>
  <Writable>true</Writable>
  <Notify>false</Notify>
  <Type>STR</Type>
  <Max>6</Max>
  <Ini>10000V</Ini>
  <LCID>0x804</LCID>
</Reg>
```

| 字段 | 说明 |
|---|---|
| `Addr` | 寄存器地址（十进制）；工程内唯一 |
| `Name` / `Comment` | 名称/备注，可为空 |
| `Readable` / `Writable` / `Notify` | 可读/可写/变化上报 |
| `Type` | `U8` / `U16` / `STR` |
| `Min` / `Max` | 数值范围（`STR` 的 `Max` 为最大长度） |
| `Ini` | 初始值（字符串形式） |
| `LCID` | 语言（样本 `0x804`） |

字段顺序与约束见 `[C-602]`–`[C-605]`。

### 1.2 系统寄存器（`config/sysregs.xml`）

```xml
<Doc><Regs>
  <Reg><Addr>65280</Addr><Writable>true</Writable><Notify>false</Notify></Reg>
</Regs></Doc>
```

样本共 `0xFF00–0xFF19`；与工程寄存器分开存放。

### 1.3 地址分配建议

- 样本工程寄存器地址分布在 `0–~655`，系统寄存器位于 `0xFF00+`；
- 生成时先收集用户提供的地址，再从低地址段顺序分配空闲地址；
- 具体可用上限/保留区 **TBD**（`[C-607]`）。

## 2. 设备串口指令帧（Helper / 运行时）

来源：`configs/helper.ocmfav` 样本与 `server/routes/serial.js` 既有实现。

```text
A5 5A | len_be16 | cmd(1B) | params... | [crc/ack?]
len = 1 + params.length
```

- 默认帧头 `A5 5A`（`Comm.CmdHdr=A55A`）；`len` 大端（`CmdVarLE=false` 时）。
- 样本：`A5 5A 00 04 82 00 01 05` → `len=4`、`cmd=0x82`、`params=00 01 05`。
- 是否附加 CRC/ACK 由 `initparams.xml` 的 `CmdCRC`/`CmdACK` 决定；样本两端均为 `false`。

### 2.1 已知命令

| 语义 | cmd | 备注 |
|---|---|---|
| 设置页面 `set_page` | `0x80` | 页面切换 |
| 写寄存器 `write_reg` | `0x81` | 参数按寄存器类型编码 |
| 查询 `query` | `0x82` | 样本出现 |
| 读寄存器 `read_reg` | `0x83` | 读请求 |
| 触摸配置 `touch_config` | `0x85` | 配置类 |
| 曲线数据 `curve_data` | `0x90` | 曲线数据 |

> 参数编码（寄存器地址字节序、数值宽度）尚未完整逆向，**TBD**；生成按钮 `Data` 时优先参考真实工程/`helper.ocmfav` 的同类指令。

## 3. 用户数据（按钮 Data / 页面事件）

结构见 `11-events-userdata.md`。`Type` 可为 `Bin`/`Serial`/`Script`/`Static`；样本按钮数据示例：

```xml
<Data>A5 5A 00 04 82 00 01 05<Type>Bin</Type><Data>A5 5A 00 04 82 00 01 05</Data></Data>
```

## 4. RUP 串口资源更新

来源：`rup.exe` 逆向 + `server/services/rupProtocol.js`；串口 8N1，默认 115200（可选 230400/460800/921600）。

```text
帧: A5 5A | len_be16 | payload | crc16_be
len = payload.length + 2;  整帧 = payload.length + 6
CRC16 = Modbus (poly 0xA001, init 0xFFFF)，覆盖 payload
CRC32 = 标准 CRC32，大端写出
```

| 步骤 | 方向 | payload |
|---|---|---|
| 握手 | 主机 → 设备 | `01 01` + `size_be32`（12 字节帧） |
| 窗口回复 | 设备 → 主机 | `01 01` + `len_be16` + `offset_be32` + `timeoutFactor_be16`（16 字节帧） |
| 写请求 | 主机 → 设备 | `01 01`（8 字节帧） |
| 数据块 | 主机 → 设备 | `data[offset, offset+len)` + `crc32_be` |
| 完成 | 主机 → 设备 | `01 02` |
| 设备错误 | 设备 → 主机 | `01 8x` / `01 Fx` |
| 超时重发 | — | `01 FD` |
| 无效回复 | — | `01 FF` |

> 未接真机验证（`[C-906]`）。

## 5. 固件升级（firmware.exe 串口）

见 `14-firmware-rup.md` 的完整帧与流程；摘要：

- 握手：`A5 5A 00 09 80 FF 00 "update"` → 期待 `C3 3C A5 5A`
- 固件头：`A5 5A 3C C3 | size_be32 | crc32_be32` → 期待 `0xFC`
- 数据：分块发送 → 每块期待 `0xFC`

## 6. USB

- `CProjUsb` 设备：VID `0x0ADC`、PID `0x0021`（`[C-905]`）。
- `firmver.exe` 读取固件版本命令：`0xF014`/`0xF015`（`OCMReadStringW`）；USB 读写层细节未接入，**TBD**。
- `uploader.exe`（工程下载）仅走 USB，协议未还原，**TBD**。

## 7. 真机回归清单

1. 串口指令：`set_page`/`write_reg`/`read_reg` 在目标固件上的实际应答；
2. `CmdCRC=true`/`CmdACK=true`/`CmdVarLE=true` 的帧格式；
3. RUP 各步骤时序、块大小与超时；
4. 固件升级握手/擦写/校验/重启完整流程；
5. USB 版本读取与工程下载（`firmver.exe`/`uploader.exe`）。
