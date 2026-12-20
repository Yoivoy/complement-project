# -*- coding: utf-8 -*-
"""
《补码加减法演示器》
功能：输入两个十进制整数，选择加法或减法，用 8 位二进制补码完成运算，
并在界面中分步骤展示：补码转换 -> 逐位相加 -> 溢出判断 -> 输出结果。

模块分工说明（按真实 PR 记录）：
- 赵连强（UI，PR #4）：create_ui()、清空按钮、按钮行布局、回车和小键盘回车绑定。
- 高天翔（算法，PR #5）：is_within_range()、overflow_status() 抽取，配合补码转换、取负和加减法主逻辑。
- 周世愿（测试，PR #3）：test_algorithm.py 中的正常、溢出和非法输入回归用例。
- 宋奥祥（文档，PR #2/#6）：需求设计文档和 README 测试说明。
"""

import tkinter as tk
from tkinter import ttk, scrolledtext

BITS = 8
MIN_VALUE = -(2 ** (BITS - 1))      # 8 位补码最小值：-128
MAX_VALUE = 2 ** (BITS - 1) - 1     # 8 位补码最大值：127
MASK = (1 << BITS) - 1


def to_twos_complement(value, bits=BITS):
    """把十进制整数转换为指定位数的二进制补码字符串。"""
    value = int(value)
    if value < 0:
        magnitude = (1 << bits) + value  # 负数：2^n + 负数
    else:
        magnitude = value
    return format(magnitude & MASK, f"0{bits}b")


def negate_complement(complement, bits=BITS):
    """对补码取负：按位取反后加 1，减法运算中使用。"""
    inverted = "".join("1" if ch == "0" else "0" for ch in complement)
    value = (int(inverted, 2) + 1) & MASK
    return format(value, f"0{bits}b")


def complement_to_decimal(complement, bits=BITS):
    """把二进制补码字符串还原为十进制整数。"""
    value = int(complement, 2)
    if complement[0] == "1":
        value = value - (1 << bits)
    return value

def is_within_range(value):
    """判断十进制整数是否在 8 位补码表示范围内"""
    return MIN_VALUE <= value <= MAX_VALUE
    
def validate_input(text):
    """校验输入是否为 8 位补码可表示的十进制整数。"""
    try:
        value = int(str(text).strip())
    except (TypeError, ValueError):
        return False, "请输入整数，不能是小数、文字或空内容。"
    if not is_within_range(value):
        return False, f"输入超出 8 位补码范围：{MIN_VALUE} ~ {MAX_VALUE}。"
    return True, value
def overflow_status(sign_a, sign_b, sign_res):
    """判断补码加法是否溢出：同号相加后结果符号改变则溢出"""
    return sign_a == sign_b and sign_a != sign_res

def calc_buma(num1, num2, op, bits=BITS):
    """
    计算补码加减法。

    参数：
        num1: 第一个十进制整数
        num2: 第二个十进制整数
        op: "加法" 或 "减法"

    返回：
        dict，包含 valid、message、steps、overflow、result、
        complement_a、complement_b、sum_complement。
        steps 为按顺序展示的计算步骤字符串列表。
    """
    steps = []

    ok1, a = validate_input(num1)
    if not ok1:
        return {"valid": False, "message": a, "steps": []}

    ok2, b = validate_input(num2)
    if not ok2:
        return {"valid": False, "message": b, "steps": []}

    # 减法：a - b 等价于 a + (-b)，先求 -b 的补码
    if op == "减法":
        negative_b = -b
        if not is_within_range(negative_b):
            return {
                "valid": False,
                "message": f"减去 {b} 等价于加上 {negative_b}，超出 8 位补码范围。",
                "steps": [],
            }
        complement_b = to_twos_complement(negative_b, bits)
        b_description = f"减法：{a} - {b} 等价于 {a} + ({negative_b})，{negative_b} 的补码为 {complement_b}"
    else:
        complement_b = to_twos_complement(b, bits)
        b_description = f"加法：B={b} 的 8 位补码为 {complement_b}"

    complement_a = to_twos_complement(a, bits)

    # 步骤 1：补码转换
    steps.append(f"[1] 补码转换")
    steps.append(f"    A={a:>4}，8 位补码：{complement_a}")
    steps.append(f"    {b_description}")

    # 步骤 2：模拟逐位相加
    carry = 0
    result_bits = []
    column_steps = []

    # 二进制加法从最低位（索引 bits-1）向最高位（索引 0）计算进位
    result_bits = ["0"] * bits
    for i in range(bits - 1, -1, -1):
        bit_a = int(complement_a[i])
        bit_b = int(complement_b[i])
        sum_bit = bit_a + bit_b + carry
        result_bit = sum_bit % 2
        next_carry = sum_bit // 2
        position = "符号位" if i == 0 else f"第 {i} 位"
        column_steps.append(
            f"    {position}：{bit_a} + {bit_b} + 进位 {carry} = {sum_bit}，"
            f"本位结果 {result_bit}，向下一位进位 {next_carry}"
        )
        result_bits[i] = str(result_bit)
        carry = next_carry

    sum_complement = "".join(result_bits)
    steps.append("[2] 执行补码加法（逐位相加，最高位产生的进位自动丢弃）")
    steps.extend(column_steps)
    steps.append(f"    相加结果补码：{sum_complement}（最终进位 {carry} 丢弃）")

    # 步骤 3：溢出判断
    sign_a = complement_a[0]
    sign_b = complement_b[0]
    sign_result = sum_complement[0]
    # 两个补码加数符号相同，但结果符号不同，说明发生溢出
    overflow = overflow_status(sign_a, sign_b, sign_result)
    reason = (
        "两个加数符号相同，结果符号不同，因此发生溢出。"
        if overflow
        else "加数符号不同，或结果符号与加数一致，未发生溢出。"
    )
    steps.append("[3] 溢出检查（OF）")
    steps.append(f"    A 符号位={sign_a}，B 补码符号位={sign_b}，结果符号位={sign_result}")
    steps.append(f"    {reason}")
    steps.append(f"    溢出标志 OF = {1 if overflow else 0}")

    # 步骤 4：输出结果
    result = complement_to_decimal(sum_complement, bits)
    steps.append("[4] 输出结果")
    steps.append(f"    结果补码：{sum_complement}")
    if overflow:
        steps.append(f"    提示：8 位补码表示范围溢出，按补码解码得到的十进制为 {result}，不代表真实数学结果。")
    else:
        steps.append(f"    十进制结果：{result}")

    return {
        "valid": True,
        "message": "计算完成",
        "steps": steps,
        "overflow": overflow,
        "result": result,
        "complement_a": complement_a,
        "complement_b": complement_b,
        "sum_complement": sum_complement,
    }


def on_calculate(output_box):
    """点击“开始计算”后的事件处理：读取输入、调用算法、展示步骤。"""
    num1_text = entry_a.get()
    num2_text = entry_b.get()
    op = op_choice.get()

    output_box.delete("1.0", tk.END)
    result = calc_buma(num1_text, num2_text, op)

    if not result["valid"]:
        output_box.insert(tk.END, result["message"] + "\n")
        return

    for line in result["steps"]:
        output_box.insert(tk.END, line + "\n")


def create_ui(root):
    """创建 Tkinter 界面：两个输入框、运算符下拉框、按钮、步骤文本框。"""
    root.title("补码加减法演示器")
    root.geometry("760x620")
    root.resizable(False, False)

    title = tk.Label(root, text="8 位二进制补码加减法演示", font=("Microsoft YaHei", 18, "bold"))
    title.pack(pady=16)

    form = tk.Frame(root)
    form.pack(pady=8, padx=20, fill=tk.X)

    tk.Label(form, text="整数 A：", font=("Microsoft YaHei", 12)).grid(row=0, column=0, padx=6, sticky="e")
    global entry_a
    entry_a = tk.Entry(form, font=("Consolas", 14), width=12, justify="center")
    entry_a.grid(row=0, column=1, padx=6)

    tk.Label(form, text="运算符：", font=("Microsoft YaHei", 12)).grid(row=0, column=2, padx=6, sticky="e")
    global op_choice
    op_choice = ttk.Combobox(form, values=["加法", "减法"], state="readonly", width=10, font=("Microsoft YaHei", 12))
    op_choice.current(0)
    op_choice.grid(row=0, column=3, padx=6)

    tk.Label(form, text="整数 B：", font=("Microsoft YaHei", 12)).grid(row=0, column=4, padx=6, sticky="e")
    global entry_b
    entry_b = tk.Entry(form, font=("Consolas", 14), width=12, justify="center")
    entry_b.grid(row=0, column=5, padx=6)

    btn_row = tk.Frame(root)
    btn_row.pack(pady=12)

    def clear_form():
        entry_a.delete(0, tk.END)
        entry_b.delete(0, tk.END)
        output_box.delete("1.0", tk.END)
        entry_a.focus_set()

    run_button = tk.Button(
        btn_row, text="开始计算", font=("Microsoft YaHei", 13, "bold"),
        bg="#2563eb", fg="white", activebackground="#1d4ed8",
        command=lambda: on_calculate(output_box), width=14, height=1
    )
    run_button.pack(side=tk.LEFT, padx=6)

    clear_button = tk.Button(
        btn_row, text="清空", font=("Microsoft YaHei", 12),
        bg="#e5e7eb", fg="#111827", activebackground="#d1d5db",
        command=clear_form, width=10, height=1
    )
    clear_button.pack(side=tk.LEFT, padx=6)

    root.bind("<Return>", lambda event: on_calculate(output_box))
    root.bind("<KP_Enter>", lambda event: on_calculate(output_box))

    output_box = scrolledtext.ScrolledText(
        root, font=("Consolas", 12), wrap=tk.WORD, width=86, height=19,
        bg="#f8fafc", fg="#1f2937"
    )
    output_box.pack(padx=20, pady=10, fill=tk.BOTH, expand=True)

    tip = tk.Label(root, text="范围提示：8 位补码可表示 -128 ~ 127；减法会自动转换为加上减数的负补码。",
                   font=("Microsoft YaHei", 10), fg="#6b7280")
    tip.pack(pady=6)
    return output_box



if __name__ == "__main__":
    app = tk.Tk()
    output_box = create_ui(app)
    app.mainloop()
