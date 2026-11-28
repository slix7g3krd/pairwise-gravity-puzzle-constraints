# pairwise-gravity-puzzle-constraints

## 领域

游戏、图形与多媒体

## 主题

重力翻转解谜与多物体约束

## 说明

重力向量快照、插槽基变换、约束迭代收敛。

初始状态下 `game/gravity.py` 中所有函数抛出 `NotImplementedError`，测试全部失败。
修复实现后运行：

```bash
python -m pytest -q
```

期望全部通过。
