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
| Cabinet communication | Windows readiness waiting and separate Solo/Local and LAN configurations | [Runtime profiles](docs/ENGINEERING.md#runtime-profiles) |
| Hosted startup | Separate signals for process creation, first frame submission, activation and shutdown | [Host interface](docs/ENGINEERING.md#external-integration) |
| Local VS | Two Runtime processes maintain independent input, game state, rendering and audio while exchanging native cabinet data | [Cabinet link](https://github.com/hyp36rmax/project-ot/blob/main/docs/technical-journal.md#two-independent-cabinets) |
| LAN VS | A dedicated receive worker handles network traffic while each station runs its own cabinet | [Transport](docs/ENGINEERING.md#cabinet-communication) · [Initialization](https://github.com/hyp36rmax/project-ot/blob/main/docs/technical-journal.md#network-initialization-research) |
| RC2 builds | Solo, Local VS and Training share one native build. LAN VS uses a separate transport build from matching source | [Runtime variants](https://github.com/hyp36rmax/project-ot/blob/main/docs/technical-journal.md#native-runtime-variants) · [Build records](https://github.com/hyp36rmax/project-ot/blob/main/docs/technical-journal.md#preserving-validated-binaries) |

### PROJECT OT RC2 engineering

Flycast Lean VOOT runs each NAOMI cabinet. PROJECT OT routes player input, coordinates sessions and presents gameplay. [Engineering & Technical Journal](https://github.com/hyp36rmax/project-ot/blob/main/docs/technical-journal.md) follows a Twin-Stick input from controller acquisition through JVS, SH-4 execution, PowerVR rendering and display output.

#### Where each cabinet spends CPU time

A repeated lookup can be inexpensive once and costly across a full match. Early studies isolated SH-4 block selection, PowerVR command parsing, texture palette conversion and DX11 state changes. Each figure measures a particular workload. Adding those percentages together would overstate gains during combat.

![Historical component measurements across separate Runtime workloads](https://cdn.jsdelivr.net/gh/hyp36rmax/project-ot@d22646013426a1c8b514e02aed14b3f4003bebfc/assets/journals/engineering/01-components.png)

[Runtime profiling](https://github.com/hyp36rmax/project-ot/blob/main/docs/technical-journal.md#identifying-avoidable-work) · [Rejected experiments](https://github.com/hyp36rmax/project-ot/blob/main/docs/technical-journal.md#lessons-from-rejected-experiments) · [Flycast 2.7 comparison](https://github.com/hyp36rmax/project-ot/blob/main/docs/technical-journal.md#published-rc2-performance-comparison)

#### From Twin-Stick to JVS

At 60 Hz, one gameplay frame spans about 16.67 ms. Polling every millisecond gives each player more chances to deliver a fresh direction or trigger press before VOOT samples input. A controller reporting less frequently can still return the same state across several polls.

![Controller acquisition before and after polling changes](https://cdn.jsdelivr.net/gh/hyp36rmax/project-ot@d22646013426a1c8b514e02aed14b3f4003bebfc/assets/journals/engineering/02-polling.png)

| Area | How it works | Research |
| --- | --- | --- |
| Input delivery | A dedicated controller worker targets 1000 Hz. One host study measured 996.72 Hz with a 1.29 ms P95 polling interval. Physical response also depends on hardware and display timing. | [Acquisition study](https://github.com/hyp36rmax/project-ot/blob/main/docs/technical-journal.md#controller-acquisition-study) · [Input path](https://github.com/hyp36rmax/project-ot/blob/main/docs/technical-journal.md#input-delivery) |
| Twin-Sticks | Controller assignments follow each player through gameplay and menus. Dedicated profiles cover Reflex Adapt, Raphnet, HORI and Tanita. | [SEGA controllers](https://github.com/hyp36rmax/project-ot/blob/main/docs/technical-journal.md#original-sega-controllers) · [Modern Twin-Sticks](https://github.com/hyp36rmax/project-ot/blob/main/docs/technical-journal.md#modern-twin-sticks) |

#### Frame pacing and linked cabinets

A dash can register on time while its first visible frame waits behind an earlier one. Following completed frames through presentation helped separate input delivery from display delay. Physical button-to-screen timing still needs a hardware measurement.

![How queued frames affect presentation timing](https://cdn.jsdelivr.net/gh/hyp36rmax/project-ot@d22646013426a1c8b514e02aed14b3f4003bebfc/assets/journals/engineering/03-presentation.png)

| Area | How it works | Research |
| --- | --- | --- |
| Frame presentation | A finished frame can still wait in a display queue. Tracking render completion and presentation separately helped identify avoidable buffering. | [Presentation delay](https://github.com/hyp36rmax/project-ot/blob/main/docs/technical-journal.md#discovering-delayed-frame-presentation) · [Hardware](https://github.com/hyp36rmax/project-ot/blob/main/docs/technical-journal.md#development-hardware) |
| Cabinet synchronization | During one linked combat study, P1 sustained 59.89 FPS and P2 sustained 59.88 FPS. Frame intervals and input delivery were measured separately for both players. | [SYNC25](https://github.com/hyp36rmax/project-ot/blob/main/docs/technical-journal.md#sync25-engineering-measurements) · [Combat timing](https://github.com/hyp36rmax/project-ot/blob/main/docs/technical-journal.md#evaluating-synchronization-during-combat) |
| Display layouts | Local VS supports side by side, stacked and dedicated displays. LAN players can change aspect ratio independently during combat with F6. | [Viewport layouts](https://github.com/hyp36rmax/project-ot/blob/main/docs/display.md) · [Station settings](https://github.com/hyp36rmax/project-ot/blob/main/docs/technical-journal.md#independent-station-configuration) |
| Player identity and ping | Each viewport can show its player handle. LAN VS displays measured round-trip time when available. Station names identify PCs during discovery. | [Gameplay overlays](https://github.com/hyp36rmax/project-ot/blob/main/docs/technical-journal.md#player-name-and-network-ping) |

At 1920 × 1080 per cabinet, Local VS renders about 4.15 million pixels across both views per frame. At 3840 × 2160 per cabinet, that grows to 16.59 million. Internal pixel count describes rendering workload. Actual frame time also depends on scene complexity, CPU work and GPU capacity.

[Rendering workload](https://github.com/hyp36rmax/project-ot/blob/main/docs/technical-journal.md#internal-rendering-workload) · [Measurement limits](https://github.com/hyp36rmax/project-ot/blob/main/docs/technical-journal.md#understanding-measurement-limitations) · [Future NAOMI hardware comparisons](https://github.com/hyp36rmax/project-ot/blob/main/docs/technical-journal.md#original-naomi-comparisons)

#### Reading an attack frame by frame

A weapon can fire several times during one attack. A projectile spawn marks one event within that attack. Spacing between shots describes firing rhythm. To measure recovery, follow when normal actions become available again. A valid cancel can open earlier.

![Walking RW in Training with steel blue Startup, amber Active, mauve Recovery and green cancel eligibility](https://cdn.jsdelivr.net/gh/hyp36rmax/project-ot@d22646013426a1c8b514e02aed14b3f4003bebfc/assets/journals/engineering/04-frame-meter.png)

Porcupine’s research provided frame timing references. Mizuumi supplied move descriptions and command references. Native gameplay observations helped distinguish individual weapon events from action phases.

| Area | How it works | Research |
| --- | --- | --- |
| Training frame data | Shared action recognition combines movement, animation, weapon events and action availability across Virtuaroids. Frame Meter shows Startup, Active and Recovery with a separate lane for cancel windows. | [Action recognition](https://github.com/hyp36rmax/project-ot/blob/main/docs/technical-journal.md#shared-action-recognition) · [Frame Meter](https://github.com/hyp36rmax/project-ot/blob/main/docs/technical-journal.md#frame-meter) · [Cancels](https://github.com/hyp36rmax/project-ot/blob/main/docs/technical-journal.md#recovery-and-cancellation-research) |
| Two-player Training | Each player gets independent Input History, Input Rhythm, Frame Data and meters. F4 cycles views during combat. Pause hides overlays. | [Player views](https://github.com/hyp36rmax/project-ot/blob/main/docs/technical-journal.md#independent-two-player-training) · [Input Rhythm](https://github.com/hyp36rmax/project-ot/blob/main/docs/technical-journal.md#input-rhythm) |
| Recording and playback | Six shared slots retain player ownership and gameplay timing. Once, Loop and Random playback leave opposing controls live. | [Recording modes](https://github.com/hyp36rmax/project-ot/blob/main/docs/technical-journal.md#six-shared-recording-slots) · [Linked Training fixes](https://github.com/hyp36rmax/project-ot/blob/main/docs/technical-journal.md#linked-training-corrections) |

[Timing references](https://github.com/hyp36rmax/project-ot/blob/main/docs/technical-journal.md#establishing-frame-timing) · [Recording ownership](https://github.com/hyp36rmax/project-ot/blob/main/docs/technical-journal.md#recording-ownership)

#### VMUs, arenas and linked gameplay

Switching cabinet roles should leave each player’s custom VR on their own station. Both cabinets also need to agree on where a fight takes place. A matching stage ID alone can’t verify movement or collision behavior.

| Area | How it works | Research |
| --- | --- | --- |
| VMU ownership | Local players keep separate cards. Each LAN station uses its own P1 card regardless of MASTER or SLAVE assignment. | [Cabinet setup](https://github.com/hyp36rmax/project-ot/blob/main/docs/technical-journal.md#native-cabinet-initialization) · [LAN ownership](https://github.com/hyp36rmax/project-ot/blob/main/docs/technical-journal.md#lan-vs-ownership) · [Custom emblems](https://github.com/hyp36rmax/project-ot/blob/main/docs/technical-journal.md#vmu-presentation) |
| Secret arenas | Both cabinets agree on arena IDs. Distorted Shrine, Tangram Zero Orbit, Space Carrier and Training Grid each needed separate checks for movement and collision behavior. | [Linked results](https://github.com/hyp36rmax/project-ot/blob/main/docs/technical-journal.md#linked-arena-validation) · [Free-floating combat](https://github.com/hyp36rmax/project-ot/blob/main/docs/secret-arena-research.md#discovering-free-floating-combat) · [Grid boundaries](https://github.com/hyp36rmax/project-ot/blob/main/docs/secret-arena-research.md#three-independent-responsibilities) |
| Arena resources | First launch prepares Space Carrier and Training Grid resources locally from a compatible player-supplied archive. | [Resource preparation](https://github.com/hyp36rmax/project-ot/blob/main/docs/secret-arena-research.md#local-arena-resource-preparation) · [Space Carrier](https://github.com/hyp36rmax/project-ot/blob/main/docs/secret-arena-research.md#creating-an-orbital-setting) |
| Hidden Virtuaroids | Matching unlock settings extend AJIM access to LAN VS. Prototype Temjin and Prototype Raiden retain their selection combinations. | [Character access](https://github.com/hyp36rmax/project-ot/blob/main/docs/technical-journal.md#hidden-virtuaroids) · [Development history](https://github.com/hyp36rmax/project-ot/blob/main/docs/development-history.md#ajim-and-prototype-virtuaroids) |

Automated linked sessions covered all four arenas. Tangram Zero Orbit required matching free-floating movement. Training Grid required matching floor boundaries and projectile collisions. Across 265 paired gameplay frames, both cabinets reported matching health.

[VMU save formats](https://github.com/hyp36rmax/project-ot/blob/main/docs/technical-journal.md#supported-save-formats) · [Secret Arena Research](https://github.com/hyp36rmax/project-ot/blob/main/docs/secret-arena-research.md)

#### Matching RC2 binaries to source

Release records identify each native build and its corresponding source. RC2 retained validated binaries for distribution. Historical component measurements, clean build checks and physical gameplay validation cover different questions.

[RC2 development decisions](https://github.com/hyp36rmax/project-ot/blob/main/docs/development-history.md#every-frame-matters) · [Release qualification](https://github.com/hyp36rmax/project-ot/blob/main/docs/technical-journal.md#release-qualification)

![Public runtime architecture separating original Flycast emulation, Lean modifications and external host responsibilities](https://cdn.jsdelivr.net/gh/hyp36rmax/flycast-lean-voot@10bcabfb08637e78c42407bf4548cb52e1184df7/docs/assets/architecture/runtime-interfaces.svg)

A matched 3840×1080 Solo replay shows the visibility correction restoring the far mesh at the left edge:

![VIS-01: matched 3840×1080 frames, with the far left-edge mesh absent before the guest visibility correction and present afterward](https://cdn.jsdelivr.net/gh/hyp36rmax/flycast-lean-voot@10bcabfb08637e78c42407bf4548cb52e1184df7/docs/assets/rendering/voot-visibility-comparison.png)

Left: original visibility. Right: correction enabled. Both captures retain the same projection and vertical framing. This documents restored geometry submission, not a gameplay FPS gain. [Full-resolution captures and provenance](docs/rendering/RENDERING.md#vis-01-matched-gameplay-comparison) · [Projection and clipping diagram](docs/assets/rendering/horplus-clipping.svg)

Gameplay captures show original SEGA artwork.

## Performance and Validation

**What each benchmark measures**

- **Flycast Lean VOOT Runtime** handles SH-4 execution, PowerVR parsing, DX11 rendering and cabinet communication. Component studies measure individual Runtime changes.
- **PROJECT OT Experience** handles host controller polling, player assignments and input routing. The 996.72 Hz result measures controller acquisition on Windows.
- **Local VS** measures both cabinets in play. The 21% reduction in average software input time and 49% relative reduction in samples over 16.67 ms compare different input paths. Synthetic inputs entered Flycast 2.7 at JVS read and Lean through the controller worker. Timing ended at host detection. These results cannot isolate either layer’s contribution or establish physical button-to-screen latency.
- **Renderer frame pacing** came from a separate comparison. P95 frame intervals fell 33% in those runs.

During short pre-RC2 Local VS runs, P1 and P2 median software input times averaged **8.39 ms** with Lean and **10.59 ms** with Flycast 2.7. [Test setup and measurement limits](docs/performance/PERFORMANCE.md#local-vs-flycast-27-vs-flycast-lean-voot) cover input timing and a separate frame pacing comparison.

![Pre-RC2 Local VS software input and frame pacing compared with Flycast 2.7](https://cdn.jsdelivr.net/gh/hyp36rmax/project-ot@765f9192abbd1eb33eac36ebbe25d03b9c1e1537/assets/rc2/local-vs-timing.png)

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
