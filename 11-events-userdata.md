# 11 · 用户数据与页面事件（OnShow / OnHide）

> 约束见 `03-constraints.md`；结构来自 `pcl.dll` `CPersistBase::SaveUserData` 与 builder 编译验证。

## 1. 结构

`OnShow` / `OnHide` 是页面 `<Prop>` 的可选子元素；按钮/跳转的数据也复用同类结构。

### 1.1 Bin（字节数据）

```xml
<OnShow>紧凑HEX<Type>Bin</Type><Data>A5 5A 00 04 82 00 01 05</Data></OnShow>
```

- 父节点文本：**紧凑大写 HEX**（如 `A55A...`），原版 `LoadUserData` 可能忽略它，但样本保留；
- `<Type>`：`Unk` / `Bin` / `Serial` / `Script` / `Static`；
- `<Data>`：空格分隔的 HEX，或类型对应的内容；
- 样本按钮完整形式：

```xml
<Data>A55A000482000105<Type>Bin</Type><Data>A5 5A 00 04 82 00 01 05</Data></Data>
```

### 1.2 其他类型（语义，具体序列化 TBD）

| `Type` | 含义 | `<Data>` 预期 |
|---|---|---|
| `Bin` | 十六进制字节数据 | 空格分隔 HEX |
| `Serial` | 串口指令 | 指令文本/HEX（TBD） |
| `Script` | LUA 脚本代码 | 脚本源码（TBD） |
| `Static` | 静态值 | 字符串（TBD） |
| `Unk` | 未指定 | 样本无 |

- Web 版映射：`data`→`Bin`、`cmd`→`Serial`、`lua`→`Script`、`static`→`Static`。
- 是否每种类型都带父节点紧凑文本，**TBD**。

## 2. 页面事件顺序

```xml
<Prop>
  <ID>0</ID>
  <DefaultItem>-1</DefaultItem>
  <LCID>0x804</LCID>
  <Name>首页</Name>
  <Bk><Color>0xFF000000</Color></Bk>
  <OnShow>...</OnShow>
  <OnHide>...</OnHide>
</Prop>
```

页面 `Prop` 顺序见 `[C-402]`。事件是可选的；无事件时不写该元素。

## 3. 已确认的编译行为

- `OnShow`/`OnHide` 写入工程后，builder 编译成功，事件字节出现在 `.ocmbin` 中（`逆向`）。
- 未确认：多个事件次序、超长数据、`Script` 类型的原版校验规则（**TBD**）。

## 4. 常见问题

| 问题 | 说明 |
|---|---|
| 父文本与 `<Data>` 不一致 | 以 `<Data>` 为准生成一致内容（紧凑 HEX = 去掉空格） |
| 写小写 hex | 样本为大写；统一大写 |
| 写 `Type` 在 `<Data>` 之后 | 样本顺序：父文本 / `<Type>` / `<Data>` |
