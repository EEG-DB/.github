# 嵌入式读写基准 / Embedded storage benchmarks

基准包含 78 份公开 EDF 文件，共 1,014,020,544 字节。导入基准使用专用文件导入器，直接生成 SSTable，绕过 WAL 和 MemTable。固定 10 秒存储窗口，关闭共享 Huffman。导入后重新打开数据库，读取所有通道，在计时外逐点验证数字样本。每份文件测量三次，先取中位耗时再求和。吞吐量为源文件总字节数除以总耗时。完整 EDB 体积包含索引和头部。系统缓存开启。

完整复现请在 Storage 根目录使用 Bash、Go、C 编译器、curl 和 Python 3。脚本把文件下载到独立临时目录。仅验证流程时可把一份记录放入空目录，再将该目录传给 `python3 scripts/benchmark.py`。查看生成的 `report.md`。

区间查询基准使用预热缓存，涵盖全读、单通道一秒、多通道一秒、批量区间以及打开后读取再关闭。默认合成输入为 4 通道、512 Hz、16 秒，支持 INT16、INT24 与 FLOAT64。记录延迟、返回字节吞吐和内存分配。

| Compression profile | Import (MB/s) | All-channel query (MB/s) | EDB size (MB) | Compression ratio |
| --- | ---: | ---: | ---: | ---: |
| Fast | 260.88 | 411.29 | 513.92 | 1.97× |
| Balanced | 75.97 | 202.14 | 349.24 | 2.90× |
| Smallest | 33.99 | 114.20 | 336.88 | 3.01× |

## 复现 / Reproduction

<details>
<summary>按数据集下载 / Direct downloads by dataset and subject</summary>

- **CHB-MIT Scalp EEG** — [chb01_01.edf](https://physionet.org/files/chbmit/1.0.0/chb01/chb01_01.edf) · [chb01_02.edf](https://physionet.org/files/chbmit/1.0.0/chb01/chb01_02.edf) · [chb01_03.edf](https://physionet.org/files/chbmit/1.0.0/chb01/chb01_03.edf) · [chb01_04.edf](https://physionet.org/files/chbmit/1.0.0/chb01/chb01_04.edf) · [chb01_05.edf](https://physionet.org/files/chbmit/1.0.0/chb01/chb01_05.edf)
- **CAP Sleep Database** — [nfle1.edf](https://physionet.org/files/capslpdb/1.0.0/nfle1.edf)
- **Sleep-EDF Expanded** — [SC4001E0-PSG.edf](https://physionet.org/files/sleep-edfx/1.0.0/sleep-cassette/SC4001E0-PSG.edf) · [SC4002E0-PSG.edf](https://physionet.org/files/sleep-edfx/1.0.0/sleep-cassette/SC4002E0-PSG.edf)
- **EEG Motor Movement/Imagery · S001** — [R01](https://physionet.org/files/eegmmidb/1.0.0/S001/S001R01.edf) · [R02](https://physionet.org/files/eegmmidb/1.0.0/S001/S001R02.edf) · [R03](https://physionet.org/files/eegmmidb/1.0.0/S001/S001R03.edf) · [R04](https://physionet.org/files/eegmmidb/1.0.0/S001/S001R04.edf) · [R05](https://physionet.org/files/eegmmidb/1.0.0/S001/S001R05.edf) · [R06](https://physionet.org/files/eegmmidb/1.0.0/S001/S001R06.edf) · [R07](https://physionet.org/files/eegmmidb/1.0.0/S001/S001R07.edf) · [R08](https://physionet.org/files/eegmmidb/1.0.0/S001/S001R08.edf) · [R09](https://physionet.org/files/eegmmidb/1.0.0/S001/S001R09.edf) · [R10](https://physionet.org/files/eegmmidb/1.0.0/S001/S001R10.edf) · [R11](https://physionet.org/files/eegmmidb/1.0.0/S001/S001R11.edf) · [R12](https://physionet.org/files/eegmmidb/1.0.0/S001/S001R12.edf) · [R13](https://physionet.org/files/eegmmidb/1.0.0/S001/S001R13.edf) · [R14](https://physionet.org/files/eegmmidb/1.0.0/S001/S001R14.edf)
- **EEG Motor Movement/Imagery · S002** — [R01](https://physionet.org/files/eegmmidb/1.0.0/S002/S002R01.edf) · [R02](https://physionet.org/files/eegmmidb/1.0.0/S002/S002R02.edf) · [R03](https://physionet.org/files/eegmmidb/1.0.0/S002/S002R03.edf) · [R04](https://physionet.org/files/eegmmidb/1.0.0/S002/S002R04.edf) · [R05](https://physionet.org/files/eegmmidb/1.0.0/S002/S002R05.edf) · [R06](https://physionet.org/files/eegmmidb/1.0.0/S002/S002R06.edf) · [R07](https://physionet.org/files/eegmmidb/1.0.0/S002/S002R07.edf) · [R08](https://physionet.org/files/eegmmidb/1.0.0/S002/S002R08.edf) · [R09](https://physionet.org/files/eegmmidb/1.0.0/S002/S002R09.edf) · [R10](https://physionet.org/files/eegmmidb/1.0.0/S002/S002R10.edf) · [R11](https://physionet.org/files/eegmmidb/1.0.0/S002/S002R11.edf) · [R12](https://physionet.org/files/eegmmidb/1.0.0/S002/S002R12.edf) · [R13](https://physionet.org/files/eegmmidb/1.0.0/S002/S002R13.edf) · [R14](https://physionet.org/files/eegmmidb/1.0.0/S002/S002R14.edf)
- **EEG Motor Movement/Imagery · S003** — [R01](https://physionet.org/files/eegmmidb/1.0.0/S003/S003R01.edf) · [R02](https://physionet.org/files/eegmmidb/1.0.0/S003/S003R02.edf) · [R03](https://physionet.org/files/eegmmidb/1.0.0/S003/S003R03.edf) · [R04](https://physionet.org/files/eegmmidb/1.0.0/S003/S003R04.edf) · [R05](https://physionet.org/files/eegmmidb/1.0.0/S003/S003R05.edf) · [R06](https://physionet.org/files/eegmmidb/1.0.0/S003/S003R06.edf) · [R07](https://physionet.org/files/eegmmidb/1.0.0/S003/S003R07.edf) · [R08](https://physionet.org/files/eegmmidb/1.0.0/S003/S003R08.edf) · [R09](https://physionet.org/files/eegmmidb/1.0.0/S003/S003R09.edf) · [R10](https://physionet.org/files/eegmmidb/1.0.0/S003/S003R10.edf) · [R11](https://physionet.org/files/eegmmidb/1.0.0/S003/S003R11.edf) · [R12](https://physionet.org/files/eegmmidb/1.0.0/S003/S003R12.edf) · [R13](https://physionet.org/files/eegmmidb/1.0.0/S003/S003R13.edf) · [R14](https://physionet.org/files/eegmmidb/1.0.0/S003/S003R14.edf)
- **EEG Motor Movement/Imagery · S004** — [R01](https://physionet.org/files/eegmmidb/1.0.0/S004/S004R01.edf) · [R02](https://physionet.org/files/eegmmidb/1.0.0/S004/S004R02.edf) · [R03](https://physionet.org/files/eegmmidb/1.0.0/S004/S004R03.edf) · [R04](https://physionet.org/files/eegmmidb/1.0.0/S004/S004R04.edf) · [R05](https://physionet.org/files/eegmmidb/1.0.0/S004/S004R05.edf) · [R06](https://physionet.org/files/eegmmidb/1.0.0/S004/S004R06.edf) · [R07](https://physionet.org/files/eegmmidb/1.0.0/S004/S004R07.edf) · [R08](https://physionet.org/files/eegmmidb/1.0.0/S004/S004R08.edf) · [R09](https://physionet.org/files/eegmmidb/1.0.0/S004/S004R09.edf) · [R10](https://physionet.org/files/eegmmidb/1.0.0/S004/S004R10.edf) · [R11](https://physionet.org/files/eegmmidb/1.0.0/S004/S004R11.edf) · [R12](https://physionet.org/files/eegmmidb/1.0.0/S004/S004R12.edf) · [R13](https://physionet.org/files/eegmmidb/1.0.0/S004/S004R13.edf) · [R14](https://physionet.org/files/eegmmidb/1.0.0/S004/S004R14.edf)
- **EEG Motor Movement/Imagery · S005** — [R01](https://physionet.org/files/eegmmidb/1.0.0/S005/S005R01.edf) · [R02](https://physionet.org/files/eegmmidb/1.0.0/S005/S005R02.edf) · [R03](https://physionet.org/files/eegmmidb/1.0.0/S005/S005R03.edf) · [R04](https://physionet.org/files/eegmmidb/1.0.0/S005/S005R04.edf) · [R05](https://physionet.org/files/eegmmidb/1.0.0/S005/S005R05.edf) · [R06](https://physionet.org/files/eegmmidb/1.0.0/S005/S005R06.edf) · [R07](https://physionet.org/files/eegmmidb/1.0.0/S005/S005R07.edf) · [R08](https://physionet.org/files/eegmmidb/1.0.0/S005/S005R08.edf) · [R09](https://physionet.org/files/eegmmidb/1.0.0/S005/S005R09.edf) · [R10](https://physionet.org/files/eegmmidb/1.0.0/S005/S005R10.edf) · [R11](https://physionet.org/files/eegmmidb/1.0.0/S005/S005R11.edf) · [R12](https://physionet.org/files/eegmmidb/1.0.0/S005/S005R12.edf) · [R13](https://physionet.org/files/eegmmidb/1.0.0/S005/S005R13.edf) · [R14](https://physionet.org/files/eegmmidb/1.0.0/S005/S005R14.edf)

</details>

```bash
(
  set -e
  data=$(mktemp -d)
  echo "Recordings saved in $data"
  base=https://physionet.org/files
  for path in chbmit/1.0.0/chb01/chb01_{01..05}.edf \
              eegmmidb/1.0.0/S00{1..5} \
              capslpdb/1.0.0/nfle1.edf \
              sleep-edfx/1.0.0/sleep-cassette/SC400{1,2}E0-PSG.edf; do
    if [[ $path == *.edf ]]; then
      curl -fL --retry 3 "$base/$path" -o "$data/${path##*/}"
    else
      subject=${path##*/}
      curl -fL --retry 3 "$base/$path/${subject}R[01-14].edf" -o "$data/${subject}R#1.edf"
    fi
  done
  test "$(cat "$data"/*.edf | wc -c)" -eq 1014020544
  python3 -m pip install --target scripts/.benchmark-deps lz4 zstandard
  python3 scripts/benchmark.py "$data" --count 3
)
```

<a id="storage-engine-query-benchmarks"></a>

## 区间查询 / Storage engine query benchmarks

| Workload | Description |
| --- | --- |
| Full Read | Read all persisted channels. |
| Single-channel Range | Retrieve a one-second window from one channel. |
| Multi-channel Range | Retrieve a one-second window from all channels. |
| Batch Range | Retrieve multiple channel ranges through a single API call. |
| Open–Read–Close | Open a database, retrieve a signal window, and close the database. |

```bash
python3 scripts/benchmark.py \
  --output /tmp/storage-reads \
  --filter '^BenchmarkStorageRead' \
  --count 5 \
  --benchtime 500ms
```

```bash
python3 scripts/benchmark.py \
  --input /data/record.edf \
  --flush-window auto \
  --filter '^BenchmarkStorage(WriteFlush|Read)$' \
  --output /tmp/storage-auto
```

See the [Storage Benchmark Guide](https://github.com/EEG-DB/eegdb-storage/blob/main/docs/en/benchmarks/README.md) for benchmark configuration, workload definitions, and measurement methodology.

## English

The corpus contains 78 public EDF files (1,014,020,544 bytes). The dedicated benchmark importer writes SSTables directly, bypassing WAL and MemTables. Storage used ten-second windows with shared Huffman disabled. All channels were read after reopening and digital samples verified outside the timer. Throughput divides source bytes by the sum of per-file median times across three runs. EDB sizes include indexes and headers. OS caching was enabled.

Run the download script at the Storage root with Bash, Go, a C compiler, curl and Python 3. For a smoke test, put a single recording in an empty directory and pass it to the benchmark script. Inspect the EEGDB rows in `report.md`. The separate range benchmarks use warmed caches and measure latency, returned throughput and allocation. Synthetic inputs use four channels at 512 Hz for 16 seconds. Full-scan figures do not predict network or short-range latency.
