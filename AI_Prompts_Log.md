# AI Prompts Log（AI 结对编程与 Vibe Coding 记录）

> 说明：本日志记录项目中真实使用的 AI Prompt、AI 原始输出片段、人工介入微调、Bug 修复和复核结果。核心代码由 AI 生成后，团队成员进行本地运行、集成、排错和核对，没有直接盲目复制粘贴。

## Round 1：生成 Tkinter 界面骨架（成员 B）

### 1.1 发给 AI 的 Prompt

```text
你现在是一个经验丰富的 Python GUI 开发者。请使用 Tkinter 库编写一个《补码加减法演示器》界面。要求：
1. 包含两个输入框；
2. 包含一个下拉单选框，选择“加法”或“减法”；
3. 包含一个“开始计算”按钮；
4. 包含一个大的文本框，用于输出计算步骤。
请加上详细的中文注释，确保代码可直接运行。
```

### 1.2 AI 原始输出片段

```python
import tkinter as tk
from tkinter import ttk, scrolledtext

root = tk.Tk()
root.title("补码加减法演示器")

entry_a = tk.Entry(root)
entry_b = tk.Entry(root)
op_box = ttk.Combobox(root, values=["加法", "减法"])
output = scrolledtext.ScrolledText(root)

btn = tk.Button(root, text="开始计算")
root.mainloop()
```

### 1.3 AI 输出要点

- 使用 `tkinter` 创建主窗口。
- 用 `Entry` 作为 A、B 两个整数输入框。
- 用 `ttk.Combobox` 选择加法或减法。
- 用 `Button` 绑定计算事件。
- 用 `ScrolledText` 显示多行计算步骤。

### 1.4 人工介入与微调

1. 将窗口标题改为“补码加减法演示器”。
2. 增加 8 位补码范围提示：`-128 ~ 127`。
3. 将输入框字体改为等宽字体，方便对齐二进制字符串。
4. 把界面控件创建和按钮事件分成 `create_ui()`、`on_calculate()`，方便与算法模块集成。
5. 人工检查后发现 AI 原始代码没有布局参数，补充了 `pack()`、行列对齐和按钮颜色样式。
6. 后续 PR #4 中补充清空按钮、按钮行布局，并绑定主键盘回车和小键盘回车触发计算。

## Round 2：生成补码加减法算法（成员 C）

### 2.1 发给 AI 的 Prompt

```text
你现在是一个精通计算机组成原理的 Python 工程师。请写一个函数 calc_buma(num1, num2, op)，实现十进制整数的补码加减法。要求：
1. 统一转换为 8 位二进制补码；
2. 如果是减法，转换为加上减数的负补码；
3. 模拟逐位相加过程；
4. 判断是否发生溢出，并输出溢出标志 OF；
5. 返回一个列表，包含每一步的二进制字符串过程。
```

### 2.2 AI 原始输出片段

```python
def calc_buma(num1, num2, op):
    a = format(num1 & 0xFF, "08b")
    b = format(num2 & 0xFF, "08b")

    if op == "减法":
        # AI 原始思路：减数取负后再求补码
        negative_b = -num2
        b = format(negative_b & 0xFF, "08b")

    steps = []
    carry = 0
    result = []

    for i in range(8):
        bit_a = int(a[i])
        bit_b = int(b[i])
        total = bit_a + bit_b + carry
        result.append(str(total % 2))
        carry = total // 2

    overflow = a[0] == b[0] and result[0] != a[0]
    return steps
```

### 2.3 AI 输出要点

- `to_twos_complement(value)`：将十进制数转为 8 位补码。
- `negate_complement(complement)`：对补码按位取反后加 1。
- `calc_buma()`：完成补码转换、逐位相加、溢出判断和结果还原。
- 步骤列表分为：补码转换、执行加法、溢出检查、输出结果。

### 2.4 人工介入与发现的 AI 低级错误

1. **位宽固定**：任务书要求 8 位补码，人工把位宽固定为 `BITS = 8`，并限制范围 `-128 ~ 127`。
2. **范围检查缺失**：AI 原始代码没有检查输入是否超出 8 位补码范围，也没有处理 `-B` 溢出；人工补充输入校验。
3. **减法边界**：减去一个数可能等价于加上超出范围的负数，人工增加前置判断和中文提示。
4. **返回信息不足**：AI 只返回步骤列表，人工补充 `valid`、`message`、`overflow`、`result` 等字段，方便 UI 显示错误信息。
5. **没有盲目复制**：AI 原始示例把负数直接 `& 0xFF`，人工核对后改为先判断范围，再用补码公式转换，避免非法值被静默截断。
6. 后续 PR #5 中，高天翔把范围判断和溢出判断抽取为 `is_within_range()`、`overflow_status()` 两个独立函数，并修复了中文括号和英文冒号导致的语法错误。

## Round 3：修复进位方向错误（成员 D）

### 3.1 运行现象

测试 `5 + 3` 时，界面输出结果为 `6`，正确结果应为 `8`；后续检查发现逐位相加从符号位开始计算，进位方向反了。

### 3.2 异常记录

```text
用例：5 + 3
A 补码：00000101
B 补码：00000011
错误结果补码：00000110（十进制 6）
正确结果补码：00001000（十进制 8）

测试用例：
- 5 + 3 应得 8
- 5 + (-3) 应得 2
- -5 + (-3) 应得 -8
```

该问题没有产生 Python Traceback，属于算法逻辑错误：进位应当从最低位向最高位传递，原实现从最高位开始累加，导致低位进位没有正确传到高位。

### 3.3 发给 AI 的修复 Prompt

```text
我运行了补码加法代码，发现 5 + 3 得到 6，而不是 8。
A=5 的 8 位补码是 00000101，B=3 的 8 位补码是 00000011，正确和应该是 00001000。
请检查逐位相加时的进位方向：二进制加法是否应该从最低位开始，把进位传递到更高位？
请给出修复后的完整算法函数，不要省略注释和边界处理。
```

### 3.4 AI 修复代码片段

```python
for i in range(bits - 1, -1, -1):
    bit_a = int(complement_a[i])
    bit_b = int(complement_b[i])
    sum_bit = bit_a + bit_b + carry
    result_bit = sum_bit % 2
    next_carry = sum_bit // 2

    result_bits[i] = str(result_bit)
    carry = next_carry
```

### 3.5 人工复核结果

| 用例 | 运算 | 修复后结果 | OF | 结论 |
|---|---|---:|---|---|
| 5 + 3 | 加法 | 8 | 0 | 通过 |
| 5 + (-3) | 加法 | 2 | 0 | 通过 |
| -5 + (-3) | 加法 | -8 | 0 | 通过 |
| 127 + 1 | 加法 | -128 | 1 | 通过 |
| -128 + (-1) | 加法 | 127 | 1 | 通过 |
| 5 - 3 | 减法 | 2 | 0 | 通过 |
| -5 - 3 | 减法 | -8 | 0 | 通过 |
| -128 - 1 | 减法 | 127 | 1 | 通过 |

### 3.6 回归测试脚本

上述人工复核案例已沉淀到 `test_algorithm.py`，覆盖正常加减法、两种符号溢出以及非法整数、越界整数、空输入、小数输入和空白输入。本地运行命令：

```bash
python3 test_algorithm.py
```

本次回归结果：**14 个测试用例全部通过**，包括 8 个有效计算/溢出用例和 6 个非法输入用例。6 个非法输入分别为：`128`、`-129`、`"abc"`、`""`、`"12.5"`、`"   "`。

## 最终保留的三条关键 Prompt

1. UI 骨架生成 Prompt：见 Round 1。
2. 补码算法生成 Prompt：见 Round 2。
3. 进位方向 Bug 修复 Prompt：见 Round 3。
