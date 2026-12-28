<p><img src="https://cdn.jsdelivr.net/gh/hyp36rmax/project-ot@765f9192abbd1eb33eac36ebbe25d03b9c1e1537/assets/branding/project-ot-logo.png" alt="PROJECT OT: VO Experience" width="420"></p>

# Flycast Lean VOOT

### A dedicated Flycast runtime for Virtual-On: Oratorio Tangram M.S.B.S. Ver. 5.66

**Preserving the original NAOMI arcade experience while bringing its presentation and performance forward on modern PC hardware.**

## About the Project

*Virtual-On: Oratorio Tangram* remains one of SEGA's most distinctive arcade experiences. Its fast-paced combat, precise Twin-Stick controls, and linked cabinet battles helped define what made the original game special.

Despite several console releases, preserving the original NAOMI 5.66 experience on modern hardware presents its own challenges, particularly when it comes to display compatibility, performance, and linked multiplayer.

Flycast already provides a strong foundation for running the original arcade software. Rather than recreating the game or developing another emulator from scratch, this project builds upon that foundation with targeted improvements focused on *Oratorio Tangram*.

The initial goal was straightforward: establish a reliable, lightweight runtime that preserves the original game while removing unnecessary overhead.

As development progressed, the work expanded into areas that required deeper investigation of the original NAOMI hardware behavior and Flycast's execution pipeline.

## Beyond a Lightweight Runtime

Flycast Lean VOOT is more than a stripped-down emulator build.

The project introduces source-level improvements to Flycast's existing architecture, focusing on areas where the original game's assumptions and modern PC hardware don't always align.

One of the largest efforts has been modern display support.

Simply increasing rendering resolution or stretching the original 4:3 picture isn't enough to provide proper widescreen gameplay. Achieving genuine horizontal expansion required investigating how VOOT submits geometry, how Flycast handles PowerVR clipping and projection, and how the original game determines which objects remain visible.

These investigations led to targeted corrections that allow the game world to expand horizontally while retaining the original vertical framing and preserving the underlying gameplay.

Additional work focuses on SH-4 execution efficiency, rendering performance, cabinet communications, and reliable runtime integration.

The objective isn't to change how *Oratorio Tangram* plays. It's to address the technical limitations surrounding how the original software runs and appears today.

## Development Philosophy

The original NAOMI 5.66 release remains our reference.

Gameplay mechanics, movement, weapons, timing, and arcade behavior should remain faithful to the source material. Improvements must be measurable, reproducible, and validated against that baseline.

Not every experiment becomes a permanent improvement. Some investigations expose limitations, others require a different approach, and occasionally the original behavior proves to be the better choice.

Those findings are worth preserving alongside the successful changes.

Development documentation covers the technical decisions, implementation details, measured results, and known limitations so other developers can understand the work and build upon it.

## Part of PROJECT OT

Flycast Lean VOOT began as the dedicated execution runtime for **PROJECT OT: Virtual On Experience**, a separate fan-created project focused on bringing the original arcade experience to modern Windows systems.

PROJECT OT provides the surrounding player experience, including controller management, display configuration, audio, session coordination, and multiplayer presentation.

Flycast Lean VOOT focuses on executing the original NAOMI software.

Keeping these responsibilities separate allows the runtime to remain independently maintained and documented while supporting integration with the broader PROJECT OT framework.

![How PROJECT OT connects to Flycast Lean VOOT](https://cdn.jsdelivr.net/gh/hyp36rmax/flycast-lean-voot@10bcabfb08637e78c42407bf4548cb52e1184df7/docs/assets/runtime-layers.png)

## Open Development and Preservation

Flycast Lean VOOT is derived from the open-source Flycast project and retains its applicable GPL licensing obligations.

The repository documents our modifications alongside the original upstream foundation, with appropriate attribution to Flycast's developers and the research that helped inform this work.

No commercial game ROMs, NAOMI BIOS files, or proprietary SEGA assets are included.

**Preserve the game. Improve the experience.**

## PROJECT OT RC2

Two players, two linked NAOMI cabinets, one PC. Local VS brought input timing into focus. How quickly does each player’s movement or weapon input register during combat?

![PROJECT OT RC2 Local VS combat, P1 and P2 side by side](https://cdn.jsdelivr.net/gh/hyp36rmax/project-ot@765f9192abbd1eb33eac36ebbe25d03b9c1e1537/assets/rc2/local-vertical-combat.jpg)

![Local VS cabinet communication on one PC](https://cdn.jsdelivr.net/gh/hyp36rmax/flycast-lean-voot@10bcabfb08637e78c42407bf4548cb52e1184df7/docs/assets/linked-cabinets.png)

**Controller & Performance Update** · [PROJECT OT v0.8.2-rc.2](https://github.com/hyp36rmax/project-ot/releases/tag/v0.8.2-rc.2) · [Matching Flycast Lean VOOT source](https://github.com/hyp36rmax/flycast-lean-voot/releases/tag/source-v0.8.2-rc.2)

[PROJECT OT RC2](https://github.com/hyp36rmax/project-ot/releases/tag/v0.8.0-rc.2) covers Solo, Local VS, LAN VS and Training. For a matching Runtime build, start with [RC2 Runtime source](https://github.com/hyp36rmax/flycast-lean-voot/releases/tag/source-v0.8.0-rc.2).

[Development Journal](https://github.com/hyp36rmax/project-ot/blob/main/docs/development-history.md) · [Engineering & Technical Journal](https://github.com/hyp36rmax/project-ot/blob/main/docs/technical-journal.md) · [Secret Arena Research](https://github.com/hyp36rmax/project-ot/blob/main/docs/secret-arena-research.md)

## Technical Improvements

Getting the original game running gave us a baseline. The work that followed focused on the points where its arcade assumptions meet Flycast's rendering, execution and communication paths.

| Area | Work retained in the runtime | Details |
| --- | --- | --- |
| PowerVR and DX11 | Cached state selection, presentation queue request, stable depth sorting and palette conversion | [Rendering](docs/rendering/RENDERING.md#dx11-and-powervr) |
| Hor+ presentation | Render-target-aware projection and guarded horizontal tile clipping | [Projection and clipping](docs/rendering/RENDERING.md#hor-projection-and-clipping) |
| VOOT visibility | A narrowly matched correction for horizontal bounds in Flycast's dynamic SH-4 execution path | [Visibility investigation](docs/rendering/RENDERING.md#voot-horizontal-visibility) |
| SH-4 execution | Direct MMU-off block lookup with the existing MMU-enabled fallback | [Execution study](docs/performance/PERFORMANCE.md#sh-4-block-dispatch) |
| Training telemetry | Shared memory communication for linked Training sessions, reducing repeated file access and intermittent telemetry write failures | [Engineering & Technical Journal](https://github.com/hyp36rmax/project-ot/blob/main/docs/technical-journal.md#shared-memory-training-telemetry) |
| Cabinet communication | Windows readiness waiting and separate Solo/Local and LAN configurations | [Runtime profiles](docs/ENGINEERING.md#runtime-profiles) |
| Hosted startup | Separate signals for process creation, first frame submission, activation and shutdown | [Host interface](docs/ENGINEERING.md#external-integration) |
| Local VS | Two Runtime processes maintain independent input, game state, rendering and audio while exchanging native cabinet data | [Cabinet link](https://github.com/hyp36rmax/project-ot/blob/main/docs/technical-journal.md#two-independent-cabinets) |
| LAN VS | A dedicated receive worker handles network traffic while each station runs its own cabinet | [Transport](docs/ENGINEERING.md#cabinet-communication) · [Initialization](https://github.com/hyp36rmax/project-ot/blob/main/docs/technical-journal.md#network-initialization-research) |
| RC2 builds | Solo, Local VS and Training share one native build. LAN VS uses a separate transport build from matching source | [Runtime variants](https://github.com/hyp36rmax/project-ot/blob/main/docs/technical-journal.md#native-runtime-variants) · [Build records](https://github.com/hyp36rmax/project-ot/blob/main/docs/technical-journal.md#preserving-validated-binaries) |

### Runtime engineering for PROJECT OT RC2

Flycast Lean VOOT runs each NAOMI cabinet. PROJECT OT routes player input, coordinates sessions and presents gameplay. [Engineering & Technical Journal](https://github.com/hyp36rmax/project-ot/blob/main/docs/technical-journal.md) follows a Twin-Stick input from controller acquisition through JVS, SH-4 execution, PowerVR rendering and display output.

#### Where each cabinet spends CPU time

A repeated lookup can be inexpensive once and costly across a full match. Early studies isolated SH-4 block selection, PowerVR command parsing, texture palette conversion and DX11 state changes. Each figure measures a particular workload. Adding those percentages together would overstate gains during combat.

![Historical component measurements across separate Runtime workloads](https://cdn.jsdelivr.net/gh/hyp36rmax/project-ot@d22646013426a1c8b514e02aed14b3f4003bebfc/assets/journals/engineering/01-components.png)

[Runtime profiling](https://github.com/hyp36rmax/project-ot/blob/main/docs/technical-journal.md#identifying-avoidable-work) · [Rejected experiments](https://github.com/hyp36rmax/project-ot/blob/main/docs/technical-journal.md#lessons-from-rejected-experiments) · [Flycast 2.7 comparison](https://github.com/hyp36rmax/project-ot/blob/main/docs/technical-journal.md#published-rc2-performance-comparison)

#### Frame presentation and cabinet waits

A completed frame can still wait in a presentation queue. Flycast Lean VOOT requests a shorter DXGI queue. Measuring render starts separately helps identify delays before a frame reaches that queue.

![How queued frames affect presentation timing](https://cdn.jsdelivr.net/gh/hyp36rmax/project-ot@d22646013426a1c8b514e02aed14b3f4003bebfc/assets/journals/engineering/03-presentation.png)

Each Local VS cabinet also spends time waiting for its partner. On Windows, the Runtime waits for socket readiness within the communication board’s existing deadline. A linked study measured CPU work during those waits. LAN VS uses a separate receive worker.

[Presentation timing](https://github.com/hyp36rmax/project-ot/blob/main/docs/technical-journal.md#discovering-delayed-frame-presentation) · [Cabinet communication](docs/ENGINEERING.md#cabinet-communication) · [Receive study](docs/performance/PERFORMANCE.md#naomi-receive-waiting)

#### PROJECT OT integration

PROJECT OT Experience handles controller polling, player assignments and viewport layout. Flycast Lean VOOT receives routed input and runs each cabinet. See [input delivery](https://github.com/hyp36rmax/project-ot/blob/main/docs/technical-journal.md#input-delivery), [linked combat measurements](https://github.com/hyp36rmax/project-ot/blob/main/docs/technical-journal.md#sync25-engineering-measurements) and [VMU ownership](https://github.com/hyp36rmax/project-ot/blob/main/docs/technical-journal.md#lan-vs-ownership) for examples of both layers working together.

#### Matching RC2 binaries to source

Release records identify each native build and its corresponding source. RC2 retained validated binaries for distribution. Historical component measurements, clean build checks and physical gameplay validation cover different questions.

[RC2 development decisions](https://github.com/hyp36rmax/project-ot/blob/main/docs/development-history.md#every-frame-matters) · [Release qualification](https://github.com/hyp36rmax/project-ot/blob/main/docs/technical-journal.md#release-qualification)

![Public runtime architecture separating original Flycast emulation, Lean modifications and external host responsibilities](https://cdn.jsdelivr.net/gh/hyp36rmax/flycast-lean-voot@10bcabfb08637e78c42407bf4548cb52e1184df7/docs/assets/architecture/runtime-interfaces.svg)

A matched 3840×1080 Solo replay shows the visibility correction restoring the far mesh at the left edge:

![VIS-01: matched 3840×1080 frames, with the far left-edge mesh absent before the guest visibility correction and present afterward](docs/assets/rendering/voot-visibility-comparison.png)

Left: original visibility. Right: correction enabled. Both captures retain the same projection and vertical framing. This documents restored geometry submission, not a gameplay FPS gain. [Full-resolution captures and provenance](docs/rendering/RENDERING.md#vis-01-matched-gameplay-comparison) · [Projection and clipping diagram](docs/assets/rendering/horplus-clipping.svg)

Gameplay captures show original SEGA artwork.

## Performance and Validation

### Runtime measurements

| Study | Measured change | Scope |
| --- | --- | --- |
| [PowerVR parser](docs/performance/PERFORMANCE.md#palette-conversion) | Mean parsing time fell from 854.255 to 788.963 µs per frame | Saved Solo battle, 1,200 frames per variant |
| [SH-4 dispatch](docs/performance/PERFORMANCE.md#sh-4-block-dispatch) | Mean execution cycles fell 7.35%. P99 render-start intervals grew 1.86 ms | Saved Solo battle, 600 frames per variant |
| [NAOMI receive waits](docs/performance/PERFORMANCE.md#naomi-receive-waiting) | Mean active cycles per sample fell from 11,144,486 to 67,436 on SLAVE. MASTER moved from 46,605 to 47,724 | Local link, 600 samples per cabinet |

Each study isolates a specific workload. CPU savings during a cabinet wait describe active work, not elapsed network latency.

### PROJECT OT Local VS comparison

[PROJECT OT’s Local VS study](https://github.com/hyp36rmax/project-ot/blob/main/docs/technical-journal.md#published-rc2-performance-comparison) compares Flycast 2.7 with a pre-RC2 setup using Lean. Input entered at different points, so the comparison cannot isolate Runtime gains or establish physical button-to-screen latency. A separate renderer test measured frame pacing. [Test setup and measurement limits](docs/performance/PERFORMANCE.md#local-vs-flycast-27-vs-flycast-lean-voot)

Both Windows x64 profiles passed focused build and startup checks at `e8d678072a10`. [Validation scope](docs/ENGINEERING.md#validation-scope) separates those checks from RC2 gameplay results.

The [parser figure](docs/assets/performance/rd03d-parser.svg) retains mean and P99 timings; the [SH-4 figure](docs/assets/performance/rd03e-dispatch.svg) includes the render-start P99 regression; the [NAOMI waiting figure](docs/assets/performance/rd04a-link-wait.svg) includes both cabinet roles. Detailed charts stay with their technical notes. [Figure evidence and limits](docs/assets/VISUAL-EVIDENCE.md) distinguish historical measurements from current-source validation.

![Historical SH-4 dispatch study showing CPU savings and longer P99 render-start intervals](https://cdn.jsdelivr.net/gh/hyp36rmax/flycast-lean-voot@10bcabfb08637e78c42407bf4548cb52e1184df7/docs/assets/dispatch-study.png)

## Building Flycast Lean VOOT

The runtime builds as a native executable, `flycast.exe`. Our validated development configuration uses Windows x64, DX11, Lean mode and hosted startup. The [build recipe](docs/engineering/FLV-GIT01-Consolidation.md#windows-builds) records the toolchain, dependency recovery and complete CMake flags.

Use `FLYCAST_OT_LAN_TRANSPORT=OFF` for Solo/Local and `ON` for the preserved LAN transport. An external host supplies the supported runtime configuration and manages the processes. Lean mode currently excludes artwork and scraping; complete frontend exclusion remains an open qualification. [Architecture and integration](docs/ENGINEERING.md)

## Development History

Follow [Runtime source history](DEVELOPMENT_HISTORY_V1.0.md) for Git checkpoints and recovery records. Read [Behind PROJECT OT](https://github.com/hyp36rmax/project-ot/blob/main/docs/development-history.md) for development decisions from RC1 through RC2.

## Documentation

- [Engineering and runtime interfaces](docs/ENGINEERING.md)
- [Rendering, projection and visibility](docs/rendering/RENDERING.md)
- [Performance studies and limitations](docs/performance/PERFORMANCE.md)
- [Hardware and validation platform](docs/hardware/VALIDATION-PLATFORM.md)
- [Changelog](CHANGELOG.md)

### Maintainer review material

- [Editorial imports and review status](docs/DOCUMENTATION-STATUS.md)
- [Visual asset planning checklist](docs/assets/ASSET-CHECKLIST.md)

## Credits and Acknowledgments

Flycast Lean VOOT builds on [Flycast](https://github.com/flyinghead/flycast), maintained by flyinghead and its contributors, and Flycast's [reicast](https://github.com/skmp/reicast-emulator) foundation. Their emulation work, source history and attribution remain part of this project.

The runtime also retains its third-party dependency sources and notices. The engineering documents link our changes to the actual implementation and the records used to evaluate them.

## Licensing and Legal

Flycast-derived source retains the applicable GPL notices and the original [license text](LICENSE). Dependencies and other assets retain their own licensing requirements. The [licensing review](docs/LICENSING.md) records the remaining corresponding-source, notices, recipient-access and asset-rights checks before distribution.

## Upstream Flycast Reference

The [upstream reference page](docs/upstream/README.md) retains Flycast's original build badges, download links and platform instructions. Those belong to upstream Flycast. The Flycast Lean VOOT configuration and validation scope are documented above.
