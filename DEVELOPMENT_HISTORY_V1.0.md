# Development history V1.0

Follow Runtime development from Flycast 2.7 through RC2. Each checkpoint below identifies a specific source revision.

| Milestone | Commit | Source progression |
| --- | --- | --- |
| Official Flycast v2.7 | `5aa091fde632` | Original source/history on `upstream` |
| Lean selection | `ac67f7646e34` | Optional artwork/scraping exclusion |
| Hor+ and visibility | `24121fbbb6e8` | Guarded viewport/visibility integration |
| M08 integration | `7a2944477af1` | Lean and hosted lineage |
| PLAY04-R3 preservation | `f2a8b707613e` | Accepted runtime snapshot recovery |
| GOLD01 preservation | `943ce300d4b1` | Subsequent runtime/source recovery |
| Solo/Local source | `d275fdabcad18` | Preserved November variant |
| LAN source | `1a00ec4723a1` | Cabinet-link additions over Solo/Local |
| Consolidated selection | `e8d678072a10` | Explicit selection of both implementations |
| PROJECT OT RC2 source | [`6560b971b2b4`](https://github.com/hyp36rmax/flycast-lean-voot/commit/6560b971b2b49ee758875e572a3fb369419ed152) | [RC2 Runtime source](https://github.com/hyp36rmax/flycast-lean-voot/releases/tag/source-v0.8.0-rc.2) and offline restore references |

Rendering/performance studies also used isolated snapshots. Their manifests distinguish the measured studies from the later Git checkpoints. The [performance record](docs/performance/PERFORMANCE.md) identifies which implementations remain present.

## Historical recovery

The `backup/project-ot-golden` branch retains the selected runtime source, divergent history and offline dependencies. Its [manifest](https://github.com/hyp36rmax/flycast-lean-voot/blob/backup/project-ot-golden/recovery/manifest.json) records original identities and separately retained in-progress runtime work.

The five earlier preservation branches remain available. Their retirement requires maintainer approval. Existing technical records describe their own historical checkpoints.

## PROJECT OT journals

[Development Journal](https://github.com/hyp36rmax/project-ot/blob/main/docs/development-history.md) · [Engineering & Technical Journal](https://github.com/hyp36rmax/project-ot/blob/main/docs/technical-journal.md) · [Secret Arena Research](https://github.com/hyp36rmax/project-ot/blob/main/docs/secret-arena-research.md)

| Topic | Runtime record |
|---|---|
| Why the project started and why Flycast was chosen | [Approved README introduction](README.md#about-the-project) and upstream source identity |
| Establishing the Lean runtime | Lean source checkpoint in the index |
| PowerVR projection and clipping investigation | [Rendering record](docs/rendering/RENDERING.md#hor-projection-and-clipping) |
| VOOT visibility and recovered submitted geometry | [Visibility record](docs/rendering/RENDERING.md#voot-horizontal-visibility) |
| SH-4 execution and rendering performance | [Retained studies](docs/performance/PERFORMANCE.md) |
| NAOMI cabinet communication | [Communication record](docs/ENGINEERING.md#cabinet-communication) |
| Solo, Local VS and LAN preservation | Variant checkpoints and recovery manifest above |
| Unsuccessful experiments and lessons | [Recorded rejected work](docs/performance/PERFORMANCE.md#limits-and-rejected-work) |
| Consolidation, source recovery and reproducibility | Consolidation checkpoint and recovery manifest above. Rebuilds can differ from frozen binaries. |
