# Git 分支协作与冲突解决记录

> 本文记录仓库 `https://github.com/Yoivoy/complement-project` 的真实分支、Pull Request、提交合并和 README 冲突解决过程。提交哈希、PR 编号和分支名称均可在 GitHub Commit 历史、PR 页面和远程分支列表中核对。

## 1. 协作方式

- 远程仓库：`https://github.com/Yoivoy/complement-project`
- 默认分支：`main`
- 协作方式：组员在独立分支上提交修改，再发起 Pull Request 到 `main`；组长复核后合并。
- 截图留痕完成前，不提前删除历史分支；旧的空分支 `test/zhou-cases` 也暂时保留，作为分支历史证据。

## 2. 真实 PR 与提交记录

| PR | 远程分支 | 负责人 / GitHub 账号 | 修改内容 | 组员提交 | 合并提交 | 状态 |
|---|---|---|---|---|---|---|
| #1 | `docs/fix-readme-paths` | 组长 `Yoivoy` | 修正 README 链接、图片路径和文件清单 | `fb7b519` | `e26bdda` | 已合并 |
| #2 | `docs/song-requirements` | 宋奥祥 `WWA598` | 补充需求设计文档、用户操作流程、选题审核和改进记录 | `c492c6a` | `4c98b82` | 已合并 |
| #3 | `test/zhou-cases-1` | 周世愿 `zhoushiyuan-art` | 补充减法溢出和非法输入回归用例 | `c8f9a99` | `15999f1` | 已合并 |
| #4 | `feature/zhao-ui` | 赵连强 `coollight04-art` | 增加清空按钮、按钮行布局，绑定主键盘回车和小键盘回车触发计算 | `9069705`、`5db4885` | `8b6faab` | 已合并 |
| #5 | `feature/gao-algo` | 高天翔 `gaotianxiang352` | 抽取范围校验和溢出判断函数；先修复中文括号和英文冒号导致的语法错误 | `fadf31f`、`32fcb27` | `9d44f0f` | 已合并 |
| #6 | `docs/song-readme-conflict` | 宋奥祥 `WWA598` | 补充 README 回归测试说明 | `e34ee8c` | `549739c` | 已合并 |
| #7 | `docs/zhou-readme-conflict` | 周世愿 `zhoushiyuan-art` | 补充 README 回归用例数量说明，并解决与 PR #6 产生的 README 冲突 | `2d4b058`、`0353256` | `86202d8` | 已合并 |
| #8 | `docs/final-conflict-record` | 组长 `Yoivoy` | 将旧的 `main.py` 注释冲突草稿替换为 PR #6/#7 README 真实冲突记录 | `ac84843` | `31c80d2` | 已合并 |

## 3. README 冲突的真实过程

1. PR #6 来自分支 `docs/song-readme-conflict`，由宋奥祥修改 README 中的回归测试说明；该 PR 先合并进 `main`，合并提交为 `549739c`。
2. PR #7 来自分支 `docs/zhou-readme-conflict`，由周世愿基于较早的 `main` 修改 README 同一行测试说明；初始提交为 `2d4b058`。
3. PR #6 合并后，PR #7 页面提示 `README.md` 存在必须解决的冲突。冲突原因是两个 PR 修改了 README 中同一行测试说明。
4. 组长在 GitHub 网页把最新 `main` 合并进 `docs/zhou-readme-conflict`，生成冲突解决合并提交 `0353256`，提交信息为：

```text
Merge branch 'main' into docs/zhou-readme-conflict
```

5. 解决冲突时，保留双方补充的测试说明，并把周世愿版本中的错别字“有益计算”改为“有效计算”。
6. 冲突解决后，PR #7 页面显示 `No conflicts with base branch`，说明可以自动合并。组长随后合并 PR #7 到 `main`，最终合并提交为 `86202d8`。

## 4. 冲突文件与最终复核结果

- 冲突文件：`README.md`
- 冲突位置：README 本地回归测试说明同一行
- 本次冲突没有修改 `main.py` 的补码算法，也没有修改 `test_algorithm.py` 的测试数量
- 最终 `main` 分支中，`README.md`、`main.py`、`test_algorithm.py` 等文件没有残留 `<<<<<<<`、`=======`、`>>>>>>>` 冲突标记
- 合并后重新拉取最新 `main` 并运行 `test_algorithm.py`，回归测试全部通过
- 最新图形界面可正常计算，清空按钮和回车触发计算均正常

## 5. 作业截图留痕清单

| 证据类型 | 本地截图文件名 | 说明 |
|---|---|---|
| 仓库文件列表 | `01_仓库文件列表.png` | 展示源码、文档和两张图片位于仓库根目录 |
| Commit 历史最新部分 | `02a_Commit历史_最新冲突PR记录.png` | 展示 PR #6、PR #7、冲突解决合并提交和相关提交 |
| Commit 历史前面部分 | `02b_Commit历史_前面PR2到PR5记录.png` | 展示 PR #2 到 PR #5 的组员提交和合并记录 |
| PR 总览 | `03_全部PR已合并列表.png` | 展示 7 个 PR 均已合并，以及各 PR 作者 |
| 分支列表 | `04_分支列表.png` | 展示 `main`、功能分支、文档分支和测试分支 |
| 冲突前提示 | `05_冲突前_README冲突提示.png` | 展示 PR #7 合并前的 README 冲突提示 |
| 冲突解决后 | `06_冲突解决后_PR7_已合并.png` | 展示 PR #7 最终 Merged、冲突解决提交和最终合并提交 |
| 最新程序运行界面 | `07_主程序最新运行界面.png` | 展示最新界面、计算结果、清空按钮和回车操作 |

## 6. 真实分工核对

| 成员 | GitHub 账号 | 实际负责内容 |
|---|---|---|
| 组长 / 项目经理 | `Yoivoy` | 仓库创建、分支管理、PR 复核、PR 合并、冲突解决和最终测试复核 |
| 宋奥祥 | `WWA598` | 需求设计文档补充、用户操作流程和选题审核记录、README 回归测试说明 |
| 赵连强 | `coollight04-art` | Tkinter UI 调整、清空按钮、按钮行布局、回车和小键盘回车触发计算 |
| 高天翔 | `gaotianxiang352` | 算法模块化、范围校验函数、溢出判断函数抽取和语法错误修复 |
| 周世愿 | `zhoushiyuan-art` | 减法溢出和非法输入回归用例、README 回归用例数量说明 |

## 7. 记录说明

早期草稿中曾设想过“两名成员同时修改 `main.py` 注释并在本地解决冲突”的方案，但该方案没有真实发生。本项目最终真实发生并记录在案的，是 PR #6 与 PR #7 同时修改 README 同一行测试说明所引发的合并冲突；冲突在 GitHub 网页分支合并中解决，并通过 PR #7 合并回 `main`。
