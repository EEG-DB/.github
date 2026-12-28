# 从有效区间恢复时间轴

[文档目录](../../../README.md#文档目录) · [本章](README.md) · [English](../../en/tutorials/windows.md)

请求样本范围 `[1,5)`。返回的三个点在索引 1、2、4，其中第一个是有效零值。对每段减去请求起点，顺序消费紧凑数组。

<!-- run -->
```python
start, end = 1, 5
samples = [0, 9, 12]
spans = [(1, 3), (4, 5)]
values = [0] * (end - start)
valid = [False] * len(values)
offset = 0
for lo, hi in spans:
    width = hi - lo
    values[lo-start:hi-start] = samples[offset:offset+width]
    valid[lo-start:hi-start] = [True] * width
    offset += width
assert offset == len(samples)
assert values == [0, 9, 0, 12]
assert valid == [True, True, False, True]
```

第一个位置和第三个位置都是零，只有第一个参与统计。按连续有效段滤波，避免跨缺口传播。不同采样率的通道分别生成掩码。

[查询示例](https://github.com/EEG-DB/eegdb-storage/blob/main/docs/zh-CN/query-data/README.md) · [冻结和读窗](training.md)
