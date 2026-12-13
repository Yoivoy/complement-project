# -*- coding: utf-8 -*-
"""
补码算法本地回归测试。

运行方式：
    python3 test_algorithm.py

说明：本文件只测试算法函数，不启动 Tkinter 图形界面。
"""

from main import calc_buma, validate_input


def check_case(case_id, a, b, op, expected_result, expected_overflow):
    result = calc_buma(a, b, op)
    assert result["valid"], f"用例 {case_id} 应计算成功，但返回：{result['message']}"
    assert result["overflow"] is expected_overflow, (
        f"用例 {case_id} 溢出标志错误：期望 {expected_overflow}，"
        f"实际 {result['overflow']}"
    )
    assert result["result"] == expected_result, (
        f"用例 {case_id} 结果错误：期望 {expected_result}，实际 {result['result']}"
    )
    print(f"PASS 用例 {case_id}: {a} {op} {b} = {result['result']}，OF={1 if expected_overflow else 0}")


def check_invalid(case_id, text):
    ok, message = validate_input(text)
    assert not ok, f"用例 {case_id} 应校验失败，但通过了输入校验"
    print(f"PASS 用例 {case_id}: 非法输入 {text!r} 被拦截 -> {message}")


def main():
    # 正常加减法与溢出案例
    check_case(1, 5, 3, "加法", 8, False)
    check_case(2, 5, -3, "加法", 2, False)
    check_case(3, -5, -3, "加法", -8, False)
    check_case(4, 127, 1, "加法", -128, True)
    check_case(5, -128, -1, "加法", 127, True)
    check_case(6, 5, 3, "减法", 2, False)
    check_case(7, -5, 3, "减法", -8, False)
    check_case(8, -128, 1, "减法", 127, True)
    # 输入范围与格式校验
    check_invalid(8, 128)
    check_invalid(9, -129)
    check_invalid(10, "abc")
    check_invalid(11, "")
    check_invalid(12, "12.5")
    check_invalid(13, "   ")
    print("\n全部回归测试通过。")


if __name__ == "__main__":
    main()
