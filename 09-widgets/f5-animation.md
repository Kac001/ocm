# Animation · 动画

> 家族：不支持的旧类型（f5-unsupported） ｜ 状态：**tbd** ｜ builder 可用：**否**
> 先读 `03-constraints.md`（`[C-50x]`）与 `08-widgets-common.md`。

## 说明

本版 builder 不接受（[D-01]）；字段未记录。

相关差异/未验证项：[D-01]（见 `21-discrepancies.md`）。

## 字段

本版 builder 不接受该类型（`[D-01]`），未记录字段；**不要生成**。

## 替代建议

- `Animation`：按帧静态图片 + `ImageDyn`/`Timer1` 组合（需实测）；
- `Touch`：使用按钮/滑块等带触摸语义的控件（需实测）。
