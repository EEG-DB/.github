# Hand off local recordings to a team

[Documentation](../../../README.en.md#documentation) · [Chapter](README.md) · [简体中文](../../zh-CN/workflows/handoff.md)

A standalone registry and a shared Catalog have separate identity scopes. Keep the source files and local backup and verify assignments in the destination.

1. Export the required annotation JSON from Studio. Record the source study ID, time origin, channels and signal and label revisions.
2. Connect to the destination Server and reimport original files. Record the database and new IDs. Check status, rates, spans and event positions.
3. Have an administrator verify identities and duplicates. Import the matching JSON for each target study. Check the first and last intervals, montage and labels before republishing.

| Source study | Target database | Target study | Verification |
| --- | --- | --- | --- |
| `night-1` | `sleep` | `team-17` | C3 origin matches, last window pending |

Person registrations and snapshot history do not transfer automatically. Retain old snapshots for existing experiments and publish new versions in the destination.
