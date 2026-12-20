# 补码加减法演示器

一个基于 Python + Tkinter 的 8 位二进制补码加减法可视化小工具，用于展示补码转换、逐位相加、溢出判断和结果还原的完整过程。

## 功能

- 输入两个十进制整数，选择加法或减法。
- 自动转换为 8 位二进制补码。
- 减法转换为“加上减数的负补码”。
- 逐位展示二进制相加和进位过程。
- 根据符号位判断溢出标志 OF。
- 输出结果补码、十进制结果和溢出提示。

## 运行环境

- Python 3.10 或更高版本
- Tkinter（Python 官方标准库，Windows 官方安装包通常自带；部分 Linux 可通过系统包安装 `python3-tk`）

## 安装与运行

1. 克隆仓库到本地：

```bash
git clone https://github.com/Yoivoy/complement-project.git
cd complement-project
```

2. 运行主程序：

```bash
python main.py
```

如果系统默认 Python 3 命令为 `python3`，则运行：

```bash
python3 main.py
```
3. 本地回归测试（不启动图形界面）：当前共 13 个回归用例，包括 8 个有效计算/溢出用例和 5 个非法输入用例；运行 test_algorithm.py 可检查补码加减法、溢出和非法输入。

```bash
python3 test_algorithm.py
```

4. 在界面中输入整数 A、整数 B，选择“加法”或“减法”，点击“开始计算”。

## 运行截图

![运行截图](运行截图.png)

## 测试用例

| 编号 | A | B | 运算 | 预期结果 | OF |
|---|---:|---:|---|---:|---|
| 1 | 5 | 3 | 加法 | 8 | 0 |
| 2 | 5 | -3 | 加法 | 2 | 0 |
| 3 | -5 | -3 | 加法 | -8 | 0 |
| 4 | 127 | 1 | 加法 | 溢出 | 1 |
| 5 | -128 | -1 | 加法 | 溢出 | 1 |
| 6 | 5 | 3 | 减法 | 2 | 0 |
| 7 | -5 | 3 | 减法 | -8 | 0 |

## 项目文件

```text
complement-project/
├── main.py                              # 主程序：UI + 算法 + 输入校验
├── test_algorithm.py                    # 算法回归测试，覆盖正常、溢出和非法输入案例
├── README.md                            # 项目说明、运行步骤、测试用例、分工与协议
├── Project_Requirements_and_Design.md   # 需求与设计文档
├── AI_Prompts_Log.md                    # AI Prompt、原始输出片段、人工微调与 Bug 修复记录
├── Git_Conflict_Record.md                # Git 分支、PR、合并冲突解决记录
├── ui_layout.png                        # 界面布局参考图
├── 运行截图.png                          # 程序运行截图
└── .gitignore
```

## 成员贡献表

| 角色 | 姓名 | 贡献内容 |
|---|---|---|
| 组长 / 项目经理 | 杨子正 | 仓库创建、分支管理、PR 合并、冲突解决、演示录屏 |
| 成员 A（文档） | 宋奥祥 | 需求设计文档、AI Prompt 日志整理 |
| 成员 B（UI） | 赵连强 | Tkinter 界面、输入框、下拉框、按钮、输出框 |
| 成员 C（算法） | 高天翔 | 补码转换、减法取负、逐位相加、溢出判断 |
| 成员 D（测试） | 周世愿 | 本地运行、报错记录、回归测试用例、README 完善 |

## Git 协作规范

- 不直接向 `main` 分支提交代码。
- 功能开发使用 `feature/ui`、`feature/algo`、`docs/`、`fix/test-cases` 等分支。
- 冲突解决过程和截图记录见 [`Git_Conflict_Record.md`](Git_Conflict_Record.md)。
- Commit 信息示例：

```text
feat: 添加补码加减法界面
feat: 完成补码转换和溢出判断
docs: 完善需求设计和 AI Prompt 日志
fix: 修复最低位到最高位的进位顺序
```

## 开源协议声明

本项目仅用于计算机导论课程作业与教学演示，采用 **MIT License**：允许复制、修改和分发，但作者不对项目造成的任何损失承担责任。课程展示时请注明团队成员和 AI 协作过程。

## 参考概念

- 原码、反码、补码
- 8 位二进制补码表示范围：`-128 ~ 127`
- 补码加法中的进位丢弃规则
- 溢出判断：同号相加，结果符号改变则溢出
