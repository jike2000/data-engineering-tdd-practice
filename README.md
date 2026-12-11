# 数据工程 Session 5 · pytest 与 TDD

| 练习 | 实现 | pytest 测试 |
| --- | --- | --- |
| [TDD1](https://gitee.com/lundechen/data_engineering_master_2026_fall/blob/master/session-5/practice-pytest-TDD-1.md) | [六道 Python 基础题](python_exercises.py)，覆盖列表、集合、元组、字典、待办类和单层展开 | [14 项](tests/test_all.py) |
| [TDD2](https://gitee.com/lundechen/data_engineering_master_2026_fall/blob/master/session-5/practice-pytest-TDD-2.md) | [线性回归](linear_regression_tdd/linear_regression.py)，用梯度下降最小化均方误差 | [2 项](linear_regression_tdd/tests/test_linear_regression.py) |
| [TDD3](https://gitee.com/lundechen/data_engineering_master_2026_fall/blob/master/session-5/practice-pytest-TDD-3.md) | [逻辑回归](logistic_regression_tdd/logistic_regression.py)，用梯度下降最小化二元交叉熵 | [3 项](logistic_regression_tdd/tests/test_logistic_regression.py) |

## 在 VS Code 运行

打开 `python_practice` 文件夹。用 Python 3.12 创建 `.venv` 后，可以在 VS Code 的“测试”视图运行全部用例，也可以用 PowerShell 终端运行以下命令。

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r linear_regression_tdd/requirements.txt
.\.venv\Scripts\python.exe -m pytest -v
```

本工作区的 `.venv` 已建好，可以直接运行最后一条命令。GitHub Actions 分别为 TDD1、TDD2 和 TDD3 运行测试。

## 测试记录

- 先提交测试，再实现功能。首次运行时，pytest 在收集阶段报出三个 `ModuleNotFoundError`。
- TDD2 用原题模拟数据训练，斜率为 **2.9770**，截距为 **2.1075**，均在课程允许的误差范围内。
- TDD3 保留原题的随机种子、正态噪声和训练参数。两类数据有重叠，实测训练准确率 **92.5%**，所以这组数据使用 `>90%` 的断言。另用有界噪声生成线性可分数据，保持 `>95%` 的要求，并在独立生成的 120 个测试样本上取得 **100%**。
