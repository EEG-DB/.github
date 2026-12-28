# Restore a timeline from spans

[Documentation](../../../README.en.md#documentation) · [Chapter](README.md) · [简体中文](../../zh-CN/tutorials/windows.md)

Request indices `[1,5)`. The three returned values belong at indices 1, 2 and 4. The first is a valid zero. Subtract the request origin from each span and consume the compact values in order.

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

Both the first and third positions contain zero. Only the first counts toward statistics. Filter continuous spans separately to avoid crossing gaps. Build masks independently for channels with different rates.

[Query examples](https://github.com/EEG-DB/eegdb-storage/blob/main/docs/en/query-data/README.md) · [Freeze and read](training.md)
