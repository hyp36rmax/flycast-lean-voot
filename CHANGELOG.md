# Changelog

## PROJECT OT RC2: v0.8.0-rc.2

[PROJECT OT RC2](https://github.com/hyp36rmax/project-ot/releases/tag/v0.8.0-rc.2) pairs Solo and Local VS with a dedicated LAN VS Runtime profile. Each LAN station uses its own VMU and display settings. All four secret arenas support Training, Local VS and LAN VS.

[RC2 Runtime source](https://github.com/hyp36rmax/flycast-lean-voot/releases/tag/source-v0.8.0-rc.2) · [Package checksums](https://github.com/hyp36rmax/project-ot/blob/main/docs/packages.md) · [Local VS measurements](docs/performance/PERFORMANCE.md#local-vs-flycast-27-vs-flycast-lean-voot)

## Historical development checkpoint: v0.5.0-dev

[Source checkpoint e8d678072a10](https://github.com/hyp36rmax/flycast-lean-voot/commit/e8d678072a10e767f70549e967350203f007d10c)

- Added explicit selection for the preserved Solo/Local and LAN cabinet implementations.
- Retained Lean selection, DX11/PowerVR work, Hor+ clipping, guarded VOOT visibility correction and MMU-aware x64 dispatch.
- Retained hosted lifecycle, versioned input/aspect interfaces and identity resources.
- Added the retained synthetic LAN transport regression fixture.

[Engineering validation](docs/ENGINEERING.md#validation-scope) covered this checkpoint. Physical RC2 results apply to released builds.

## Preserved checkpoints

| Milestone | Source identity | Scope |
| --- | --- | --- |
| Flycast v2.7 | `5aa091fde632` | Untouched upstream reference |
| PLAY04-R3 | `f2a8b707613e` | Earlier preserved runtime source |
| GOLD01 | `943ce300d4b1` | Golden source recovery |
| Solo/Local development | `d275fdabcad18` | Preserved November 10 variant |
| LAN development | `1a00ec4723a1` | Preserved November 10 variant |
