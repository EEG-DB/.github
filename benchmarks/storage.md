<img src="../profile/assets/eegdb-icon.png" width="24" align="absmiddle" alt=""> [EEGDB](../profile/README.md) · [Guides](../README.md) · [Benchmarks](README.md)

# Embedded storage benchmarks

## Import and Query Performance

The December 16, 2026 [storage benchmark](https://github.com/EEG-DB/eegdb-storage/blob/main/docs/BENCHMARK.md) measured local imports and full-recording queries across 78 EDF/BDF files (1,014.02 MB). Each import used 10-second storage windows. After reopening the database, the benchmark queried every channel and then verified each digital sample outside the timed interval.

| Compression profile | Import (MB/s) | All-channel query (MB/s) | EDB size (MB) | Compression ratio |
| --- | ---: | ---: | ---: | ---: |
| Fast | 260.88 | 411.29 | 513.92 | 1.97× |
| Balanced | 75.97 | 202.14 | 349.24 | 2.90× |
| Smallest | 33.99 | 114.20 | 336.88 | 3.01× |

Throughput uses total source bytes divided by the sum of per-file median times over three runs. The OS cache remained enabled. These figures measure full scans and do not predict latency for short time ranges or selected channels.

## Reproduce the Benchmark

Download the 78 EDF recordings from PhysioNet (version 1.0.0 of each dataset). For a quick test, download [S001R01.edf](https://physionet.org/files/eegmmidb/1.0.0/S001/S001R01.edf) into an empty directory and pass that directory to `scripts/benchmark.py`.

<details>
<summary>Direct downloads by dataset and subject</summary>

- **CHB-MIT Scalp EEG** — [chb01_01.edf](https://physionet.org/files/chbmit/1.0.0/chb01/chb01_01.edf) · [chb01_02.edf](https://physionet.org/files/chbmit/1.0.0/chb01/chb01_02.edf) · [chb01_03.edf](https://physionet.org/files/chbmit/1.0.0/chb01/chb01_03.edf) · [chb01_04.edf](https://physionet.org/files/chbmit/1.0.0/chb01/chb01_04.edf) · [chb01_05.edf](https://physionet.org/files/chbmit/1.0.0/chb01/chb01_05.edf)
- **CAP Sleep Database** — [nfle1.edf](https://physionet.org/files/capslpdb/1.0.0/nfle1.edf)
- **Sleep-EDF Expanded** — [SC4001E0-PSG.edf](https://physionet.org/files/sleep-edfx/1.0.0/sleep-cassette/SC4001E0-PSG.edf) · [SC4002E0-PSG.edf](https://physionet.org/files/sleep-edfx/1.0.0/sleep-cassette/SC4002E0-PSG.edf)
- **EEG Motor Movement/Imagery · S001** — [R01](https://physionet.org/files/eegmmidb/1.0.0/S001/S001R01.edf) · [R02](https://physionet.org/files/eegmmidb/1.0.0/S001/S001R02.edf) · [R03](https://physionet.org/files/eegmmidb/1.0.0/S001/S001R03.edf) · [R04](https://physionet.org/files/eegmmidb/1.0.0/S001/S001R04.edf) · [R05](https://physionet.org/files/eegmmidb/1.0.0/S001/S001R05.edf) · [R06](https://physionet.org/files/eegmmidb/1.0.0/S001/S001R06.edf) · [R07](https://physionet.org/files/eegmmidb/1.0.0/S001/S001R07.edf) · [R08](https://physionet.org/files/eegmmidb/1.0.0/S001/S001R08.edf) · [R09](https://physionet.org/files/eegmmidb/1.0.0/S001/S001R09.edf) · [R10](https://physionet.org/files/eegmmidb/1.0.0/S001/S001R10.edf) · [R11](https://physionet.org/files/eegmmidb/1.0.0/S001/S001R11.edf) · [R12](https://physionet.org/files/eegmmidb/1.0.0/S001/S001R12.edf) · [R13](https://physionet.org/files/eegmmidb/1.0.0/S001/S001R13.edf) · [R14](https://physionet.org/files/eegmmidb/1.0.0/S001/S001R14.edf)
- **EEG Motor Movement/Imagery · S002** — [R01](https://physionet.org/files/eegmmidb/1.0.0/S002/S002R01.edf) · [R02](https://physionet.org/files/eegmmidb/1.0.0/S002/S002R02.edf) · [R03](https://physionet.org/files/eegmmidb/1.0.0/S002/S002R03.edf) · [R04](https://physionet.org/files/eegmmidb/1.0.0/S002/S002R04.edf) · [R05](https://physionet.org/files/eegmmidb/1.0.0/S002/S002R05.edf) · [R06](https://physionet.org/files/eegmmidb/1.0.0/S002/S002R06.edf) · [R07](https://physionet.org/files/eegmmidb/1.0.0/S002/S002R07.edf) · [R08](https://physionet.org/files/eegmmidb/1.0.0/S002/S002R08.edf) · [R09](https://physionet.org/files/eegmmidb/1.0.0/S002/S002R09.edf) · [R10](https://physionet.org/files/eegmmidb/1.0.0/S002/S002R10.edf) · [R11](https://physionet.org/files/eegmmidb/1.0.0/S002/S002R11.edf) · [R12](https://physionet.org/files/eegmmidb/1.0.0/S002/S002R12.edf) · [R13](https://physionet.org/files/eegmmidb/1.0.0/S002/S002R13.edf) · [R14](https://physionet.org/files/eegmmidb/1.0.0/S002/S002R14.edf)
- **EEG Motor Movement/Imagery · S003** — [R01](https://physionet.org/files/eegmmidb/1.0.0/S003/S003R01.edf) · [R02](https://physionet.org/files/eegmmidb/1.0.0/S003/S003R02.edf) · [R03](https://physionet.org/files/eegmmidb/1.0.0/S003/S003R03.edf) · [R04](https://physionet.org/files/eegmmidb/1.0.0/S003/S003R04.edf) · [R05](https://physionet.org/files/eegmmidb/1.0.0/S003/S003R05.edf) · [R06](https://physionet.org/files/eegmmidb/1.0.0/S003/S003R06.edf) · [R07](https://physionet.org/files/eegmmidb/1.0.0/S003/S003R07.edf) · [R08](https://physionet.org/files/eegmmidb/1.0.0/S003/S003R08.edf) · [R09](https://physionet.org/files/eegmmidb/1.0.0/S003/S003R09.edf) · [R10](https://physionet.org/files/eegmmidb/1.0.0/S003/S003R10.edf) · [R11](https://physionet.org/files/eegmmidb/1.0.0/S003/S003R11.edf) · [R12](https://physionet.org/files/eegmmidb/1.0.0/S003/S003R12.edf) · [R13](https://physionet.org/files/eegmmidb/1.0.0/S003/S003R13.edf) · [R14](https://physionet.org/files/eegmmidb/1.0.0/S003/S003R14.edf)
- **EEG Motor Movement/Imagery · S004** — [R01](https://physionet.org/files/eegmmidb/1.0.0/S004/S004R01.edf) · [R02](https://physionet.org/files/eegmmidb/1.0.0/S004/S004R02.edf) · [R03](https://physionet.org/files/eegmmidb/1.0.0/S004/S004R03.edf) · [R04](https://physionet.org/files/eegmmidb/1.0.0/S004/S004R04.edf) · [R05](https://physionet.org/files/eegmmidb/1.0.0/S004/S004R05.edf) · [R06](https://physionet.org/files/eegmmidb/1.0.0/S004/S004R06.edf) · [R07](https://physionet.org/files/eegmmidb/1.0.0/S004/S004R07.edf) · [R08](https://physionet.org/files/eegmmidb/1.0.0/S004/S004R08.edf) · [R09](https://physionet.org/files/eegmmidb/1.0.0/S004/S004R09.edf) · [R10](https://physionet.org/files/eegmmidb/1.0.0/S004/S004R10.edf) · [R11](https://physionet.org/files/eegmmidb/1.0.0/S004/S004R11.edf) · [R12](https://physionet.org/files/eegmmidb/1.0.0/S004/S004R12.edf) · [R13](https://physionet.org/files/eegmmidb/1.0.0/S004/S004R13.edf) · [R14](https://physionet.org/files/eegmmidb/1.0.0/S004/S004R14.edf)
- **EEG Motor Movement/Imagery · S005** — [R01](https://physionet.org/files/eegmmidb/1.0.0/S005/S005R01.edf) · [R02](https://physionet.org/files/eegmmidb/1.0.0/S005/S005R02.edf) · [R03](https://physionet.org/files/eegmmidb/1.0.0/S005/S005R03.edf) · [R04](https://physionet.org/files/eegmmidb/1.0.0/S005/S005R04.edf) · [R05](https://physionet.org/files/eegmmidb/1.0.0/S005/S005R05.edf) · [R06](https://physionet.org/files/eegmmidb/1.0.0/S005/S005R06.edf) · [R07](https://physionet.org/files/eegmmidb/1.0.0/S005/S005R07.edf) · [R08](https://physionet.org/files/eegmmidb/1.0.0/S005/S005R08.edf) · [R09](https://physionet.org/files/eegmmidb/1.0.0/S005/S005R09.edf) · [R10](https://physionet.org/files/eegmmidb/1.0.0/S005/S005R10.edf) · [R11](https://physionet.org/files/eegmmidb/1.0.0/S005/S005R11.edf) · [R12](https://physionet.org/files/eegmmidb/1.0.0/S005/S005R12.edf) · [R13](https://physionet.org/files/eegmmidb/1.0.0/S005/S005R13.edf) · [R14](https://physionet.org/files/eegmmidb/1.0.0/S005/S005R14.edf)

</details>

To run the full comparison from the root of an `eegdb-storage` checkout with Go, Python 3 and curl installed, use Bash. Keep all recordings in one directory because the benchmark scans only its immediate files.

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

Compare the EEGDB rows in the generated `report.md` with the table above. The script also benchmarks general-purpose compressors.

## Storage Engine Query Benchmarks

The storage benchmark suite measures persisted signal retrieval through the storage API independently of network transport.

| Workload | Description |
| --- | --- |
| Full Read | Read all persisted channels. |
| Single-channel Range | Retrieve a one-second window from one channel. |
| Multi-channel Range | Retrieve a one-second window from all channels. |
| Batch Range | Retrieve multiple channel ranges through a single API call. |
| Open–Read–Close | Open a database, retrieve a signal window, and close the database. |

The benchmark suite supports INT16, INT24, and Float64 signal workloads, as well as real EDF/BDF recordings.

The default synthetic read workload contains four channels sampled at 512 Hz for 16 seconds.

Query measurements include:

- Operation latency
- Returned signal throughput
- Memory allocation per operation
- Allocation count per operation

Run the storage query benchmarks from the `eegdb-storage` repository:

```bash
python3 scripts/benchmark.py \
  --output /tmp/storage-reads \
  --filter '^BenchmarkStorageRead' \
  --count 5 \
  --benchtime 500ms
```

Storage window configurations can also be evaluated:

```bash
python3 scripts/benchmark.py \
  --input /data/record.edf \
  --flush-window auto \
  --filter '^BenchmarkStorage(WriteFlush|Read)$' \
  --output /tmp/storage-auto
```

Standard persisted-read benchmarks use warmed caches. Results should not be interpreted as cold-disk access performance.

See the [Storage Benchmark Guide](https://github.com/EEG-DB/eegdb-storage/blob/main/docs/BENCHMARK.md) for benchmark configuration, workload definitions, and measurement methodology.
