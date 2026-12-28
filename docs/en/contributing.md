# Maintain the organization guides

[Documentation](../../README.en.md#documentation) · [简体中文](../zh-CN/contributing.md)

The profile introduces components. The root guides readers by task. Put cross-component instructions in the relevant chapter and link to component manuals for fields and settings. Update paths, examples, expected output and chapter links in both languages. Keep shared images in `docs/assets`. Update referring links when removing obsolete pages.

Run checks from the repository root using Python 3.10+. By default the checker includes available sibling repositories. Full validation needs eeg-db, eegdb-codec, eegdb-storage, eegdb-studio and eeg-simulator alongside this checkout. Install the Storage wheel to run examples.

```bash
python3 scripts/check_docs.py
python3 scripts/check_docs.py --strict --examples
```

Only standalone Python examples marked `<!-- run -->` run automatically. Server examples write records or publish snapshots. Use a test database.
