# Local AI Workstation blAIne Single-GPU Path Requirement Depth v1

## Status

Internal architecture requirement-depth artifact.

No exact future parts are selected here.

## 1. Purpose

This artifact deepens the architecture requirement posture for the formal single-GPU blAIne path before exact candidate parts are selected.

It covers micro blAIne, prime blAIne, and core blAIne only.

The owner-owned partial micro blAIne inventory path is parked and is not the baseline for this artifact.

## 2. Single-GPU Path Design Rule

Every formal blAIne build class is GPU-first.

GPU-first design is universal across all formal blAIne classes.

Use-case fit is class-specific.

The GPU class anchors the build.

The intended role determines how supporting architecture is shaped around that GPU.

The single-GPU path is not a good / better / best ladder. Each class occupies a different role-fit position.

The path must not be framed as generic customizable PCs or unrestricted custom builds.

Standard parts should be selected because they satisfy workstation requirements, not because they are already owned.

## 3. Formal Single-GPU Class Table

| Class | GPU anchor | Role-fit identity | Design position |
|---|---|---|---|
| micro blAIne | single RTX 3090 | focused backend / LoRA / RAG / support node | efficient, serious single-GPU local AI node |
| prime blAIne | single RTX 4090 | premium single-GPU developer workstation | high-performance development, inference, and creator-adjacent workstation |
| core blAIne | single RTX 5090 | high-end single-GPU command workstation | strongest single-GPU command and coordination node |

Class position describes role, not generic quality rank.

## 4. Shared Single-GPU Architecture Model

| Category | Shared single-GPU requirement |
|---|---|
| GPU anchor | One class-defining GPU drives physical, electrical, thermal, runtime, and validation requirements. |
| CPU posture | Support the role's coordination, preprocessing, development, creator, and service needs without displacing the GPU as the anchor. |
| motherboard/platform posture | Provide one high-quality GPU path plus class-appropriate lanes, memory support, M.2/storage, networking, firmware, I/O, and expansion. |
| memory posture | Match role-fit capacity, stability, kit topology, compatibility, workload, and expansion needs. |
| storage posture | Support OS/runtime, models, RAG/indexes, datasets, projects, cache/scratch, logs, media, backup, and growth as applicable. |
| PSU posture | Match the exact future GPU class with sustained headroom, transient posture, connector/cable correctness, safety margin, and serviceability. |
| cooling posture | Remove sustained CPU/GPU/storage heat within class-appropriate acoustic and placement limits. |
| case/enclosure posture | Preserve GPU fit, connector clearance, airflow, storage, expansion, cable routing, service access, and placement suitability. |
| airflow posture | Provide direct GPU intake, controlled circulation, exhaust, filtration, fan control, and recirculation management. |
| networking posture | Support local services, NAS, model/data movement, collaboration, and monitoring without assuming every class needs maximum link speed. |
| cabling/accessory posture | Provide correct power/signal paths, GPU support, fan/control, storage, networking, and serviceability accessories. |
| runtime posture | Preserve Linux-first default and a separately validated Windows-compatible preference path. |
| validation posture | Apply class- and role-specific fit, detection, thermal, power, stability, runtime, workload, acoustic, and evidence checks. |

## 5. Workload Modifier Model

Single-GPU architecture is shaped by:

- class GPU anchor
- intended role
- model, dataset, RAG, development, service, and creator workload
- concurrency and multitasking
- local versus NAS/networked storage
- placement, acoustics, power, and thermal constraints
- runtime/toolchain posture
- media workload modifiers
- bounded configurability
- validation scope

Image, video, audio, creator, capture, streaming, 3D, Unreal, Blender, NAS/network-storage, and large media-library workflows are workload modifiers.

They may alter platform lanes and slots, M.2/NVMe count, storage topology, USB4/high-speed I/O, later-reviewed Thunderbolt-class needs, capture/audio expansion, networking, acoustics, clearance, runtime, and validation.

Media modifiers shape supporting architecture around the GPU anchor; they do not replace class identity.

## 6. Runtime Posture Model

Linux-first is the default runtime posture.

Windows-compatible is a client-preference validation path.

OS/runtime posture does not create separate Windows/Linux product classes.

Windows compatibility is not identical runtime behavior.

Linux-first should lead local AI service, development, container, RAG, and command-workstation planning unless a validated toolchain requirement justifies another path.

Windows-compatible posture may be relevant for creator, GUI-heavy, capture, audio, hybrid, or Windows-dependent workflows.

Runtime posture does not authorize software setup, driver setup, remote administration, managed IT, support, warranty, repair, or production deployment.

## 7. micro blAIne Requirement Depth

### GPU anchor and role

- GPU anchor: single RTX 3090 class
- role: focused backend / LoRA / RAG / support node
- design emphasis: efficient, serious, single-GPU local AI node

micro blAIne should avoid low-quality parts and should avoid being overbuilt into a flagship by default.

It should preserve practical upgrade and serviceability posture where that does not create unnecessary cost, complexity, power, heat, or support burden.

### CPU posture

The CPU should support sustained backend services, embeddings, indexing, data preparation, RAG, local utilities, and bounded LoRA-related work without unnecessary flagship positioning.

Priorities are reliability, memory support, I/O stability, reasonable preprocessing capability, service concurrency, power/thermal balance, and supply repeatability.

### Motherboard/platform posture

The platform should provide:

- one stable full-length GPU path with suitable electrical behavior
- adequate M.2/storage expansion for system, model, RAG, data, and scratch roles
- role-appropriate memory support and future expansion
- reliable integrated networking plus an expansion path where justified
- Linux-first firmware/device compatibility
- sufficient USB/high-speed I/O for the intended support-node workflow
- practical service access and no unnecessary dual-GPU complexity

One consumer board posture must not be assumed suitable without checking lanes, M.2 interactions, firmware, memory, networking, enclosure fit, and runtime needs.

### Memory posture

The planning floor is 64 GB.

The recommended posture is 128 GB where RAG/knowledge workloads, vector indexes, data preparation, local services, LoRA/backend tasks, or heavier multitasking justify it.

Final capacity, kit composition, speed/timing posture, compatibility, expansion, and stability require later manifest and validation work.

### Storage posture

Storage should support:

- OS/runtime
- model files
- RAG/vector/index data
- datasets and project data
- logs
- cache/scratch
- future role-fit expansion

Practical separation of system and model/data growth is preferred where justified. Exact devices, capacities, counts, interfaces, filesystems, endurance, and backup remain later decisions.

### PSU posture

The PSU posture should support sustained single RTX 3090-class operation with CPU, storage, fan, connector, transient, safety, and service headroom.

Connector correctness, cable provenance, routing, and sustained behavior matter more than nameplate capacity alone.

### Cooling, airflow, and enclosure posture

The system should provide direct GPU intake, adequate sustained CPU cooling, a coherent exhaust path, storage/VRM airflow, maintainable filters, service access, and placement-appropriate acoustics.

Cooling must be selected for sustained AI workloads rather than gaming-only or decorative assumptions.

The enclosure should preserve GPU clearance, connector space, support, M.2/storage access, cable routing, and practical maintenance.

### Networking posture

Reliable local networking is required for support services, data movement, and optional NAS use.

2.5GbE-class posture may be sufficient for many micro roles, while higher-speed networking should be justified by actual data movement or NAS needs.

WiFi is convenience, not an infrastructure assumption.

### Runtime and validation posture

Linux-first service/RAG validation should cover device visibility, driver/runtime posture, memory/storage/network visibility, bounded local AI workflow sanity, sustained thermal/power behavior, and evidence limits.

Windows-compatible validation applies only where relevant and must remain separate.

Validation must be strict enough to support later candidate parts review without becoming a performance, model-support, or production claim.

### Media sensitivity and bounded configurability

Media sensitivity is moderate to high where capture, audio, storage, NAS, large libraries, creator tools, or high-speed I/O expand the role.

RAM, storage, networking, placement, acoustics, runtime, and validation depth may vary while preserving the single-RTX-3090 support-node identity.

## 8. prime blAIne Requirement Depth

### GPU anchor and role

- GPU anchor: single RTX 4090 class
- role: premium single-GPU developer workstation
- design emphasis: high-performance development, inference, creator-adjacent, and local AI workstation use

prime blAIne requires stronger platform, memory, storage, PSU, cooling, I/O, and validation posture than micro because its role and GPU constraints differ.

It must not be framed as simply better than micro.

### CPU posture

The CPU should support responsive development, builds, data preparation, RAG prototyping, local inference, agent workflow development, creator workloads where applicable, and sustained multitasking.

Selection should avoid both CPU bottlenecks and unjustified CPU overspending where the GPU remains the primary local AI anchor.

### Motherboard/platform posture

The platform should provide:

- one high-quality full-length GPU path with suitable bandwidth and firmware behavior
- sufficient GPU length, thickness, connector, and support accommodation
- strong M.2/storage expansion for projects, models, datasets, and scratch
- high-speed I/O where developer or media workflows justify it
- capture/audio/creator expansion where applicable
- role-appropriate networking options
- strong memory topology and expansion
- Linux-first compatibility plus a separately reviewed Windows-compatible path where needed

Platform selection must account for media/creator modifiers rather than assuming a gaming-focused board posture is sufficient.

### Memory posture

The planning floor is 64 GB.

The recommended posture is 128 GB where developer tooling, larger local AI workloads, RAG, datasets, services, creator applications, or heavy multitasking justify it.

Final capacity, kit topology, compatibility, expansion, and stability remain later decisions.

### Storage posture

Storage should support:

- OS/runtime and developer tools
- model libraries
- datasets
- projects and build outputs
- RAG/vector/index data
- cache/scratch and experiment outputs
- optional media-heavy working data
- logs, backup, and growth posture

Fast role-appropriate NVMe posture, thermal behavior, M.2 lane interaction, endurance, and expansion require later manifest review.

### PSU posture

The PSU posture should support sustained single RTX 4090-class operation with correct connectors, transient/headroom posture, CPU/storage load, safety margin, cable routing, enclosure fit, and serviceability.

One earlier single-GPU PSU posture must not be inherited without exact power and connector review.

### Cooling, airflow, and enclosure posture

The system should address larger GPU dimensions and heat, direct intake, connector clearance, sustained CPU/GPU operation, radiator interaction, exhaust capacity, fan quality, acoustics, and serviceability.

The enclosure must provide high-performance GPU clearance, cable-bend space, support, storage, peripheral expansion, and practical maintenance.

Appearance is not sufficient selection rationale.

### Networking posture

Developer collaboration, NAS, model/data movement, media, and project workflows may justify stronger networking than micro.

Integrated 2.5GbE-class posture may remain appropriate where workload permits; higher speed must be justified and checked against available lanes, slots, drivers, and cabling.

### Runtime and validation posture

Linux-first developer validation should cover driver/runtime visibility, development toolchain posture, local inference, memory/storage/network behavior, sustained thermals/power, peripherals, and bounded workload fit.

Windows-compatible validation may be required for creator/GUI toolchains and must record OS-specific device and runtime behavior.

Workload-fit and runtime checks should be deeper than micro because the developer and creator-adjacent role is broader.

### Media sensitivity and bounded configurability

Media sensitivity is high for capture, audio, creator applications, 3D, Unreal, Blender, large libraries, NAS, and high-speed external I/O.

RAM, storage, I/O, creator peripherals, networking, acoustics, runtime, and validation depth may vary while preserving the single-RTX-4090 developer identity.

## 9. core blAIne Requirement Depth

### GPU anchor and role

- GPU anchor: single RTX 5090 class
- role: high-end single-GPU command workstation
- design emphasis: strongest single-GPU class with high platform, storage, networking, runtime, serviceability, and validation expectations

core blAIne is the top single-GPU command node, not a generic luxury PC.

It must not be framed as simply better than prime.

### CPU posture

The CPU should support command responsiveness, high-end local AI development and inference, large RAG/knowledge workflows, agent services, builds, data preparation, creator/media modifiers, monitoring, and sustained multitasking.

Selection should avoid role-relevant bottlenecks while preserving the GPU as the architecture anchor.

### Motherboard/platform posture

The platform should use the strictest single-GPU posture in the line:

- one next-generation high-quality GPU path with suitable bandwidth and firmware behavior
- strongest single-GPU clearance, connector, support, and service access review
- substantial M.2/storage expansion and lane-awareness
- high-speed I/O for command, creator, capture, audio, or external-storage needs where justified
- strong networking options, including high-speed/NAS posture where required
- high memory capacity and expansion posture
- Linux-first compatibility and a separately validated Windows-compatible toolchain path
- future monitoring and validation needs

One consumer platform posture must not be assumed suitable across micro, prime, and core.

### Memory posture

The planning floor is 128 GB.

The recommended posture is 256 GB where high-end local AI command work, large RAG/knowledge workflows, agent services, development multitasking, creator tools, or large datasets justify it.

Final capacity, kit topology, compatibility, expansion, and stability remain later decisions.

### Storage posture

Storage should support:

- OS/runtime and command tooling
- larger model libraries
- large RAG/vector/index data
- datasets and projects
- service and agent data
- cache/scratch and experiment outputs
- optional media libraries
- logs, backup, recovery, and expansion

The posture should provide the strongest single-GPU storage, thermal, endurance, lane, and growth planning in the path.

### PSU posture

The PSU posture should support sustained single RTX 5090-class operation with the strongest single-GPU headroom, connector, cable, transient, safety, circuit-context, enclosure-fit, and serviceability expectations.

Final posture remains provisional until exact future GPU power and connector behavior are reviewed.

### Cooling, airflow, and enclosure posture

The system should address the highest single-GPU heat, size, connector, airflow, room-heat, and acoustic expectations in the path.

Direct GPU intake, strong CPU/storage cooling, exhaust capacity, radiator interaction, fan quality, filters, monitoring, and maintenance are required planning dimensions.

The enclosure must preserve next-generation GPU clearance, cable paths, storage, networking/I/O expansion, service access, and intended placement.

### Networking posture

The command-workstation role may justify high-speed networking, NAS, model/data movement, monitoring, and ecosystem connectivity.

Networking should escalate only when workload requires it and must account for interface, lanes, drivers, cabling, runtime, and validation.

### Runtime and validation posture

Linux-first command-workstation validation should cover exact future GPU and connector behavior, driver/runtime visibility, development/inference/RAG/agent workflows, memory/storage/networking, high-speed I/O, thermals, power, acoustics, and placement.

Windows-compatible validation may be relevant for creator/GUI toolchains and remains separate.

core requires the strictest single-GPU validation posture before any future parts manifest approval or sale-readiness work.

### Media sensitivity and bounded configurability

Media sensitivity is high for creator, 3D, capture, audio, large libraries, NAS, high-speed networking, and external I/O.

RAM, storage, networking, I/O, placement, acoustics, runtime, and validation depth may vary while preserving the single-RTX-5090 command identity.

## 10. Single-GPU Path Comparison Matrix

| Architecture dimension | micro blAIne | prime blAIne | core blAIne |
|---|---|---|---|
| GPU anchor | single RTX 3090 | single RTX 4090 | single RTX 5090 |
| intended role | focused backend / LoRA / RAG / support | premium single-GPU development | high-end command workstation |
| CPU posture | efficient sustained service/data preparation | responsive development/build/creator-adjacent | high-end command, development, agents, and multitasking |
| motherboard/platform posture | stable one-GPU path plus adequate M.2/networking | strong one-GPU path plus high I/O/storage/creator expansion | strictest one-GPU path plus high storage/networking/I/O/monitoring |
| memory posture | 64 GB floor; 128 GB recommended for heavier role-fit use | 64 GB floor; 128 GB recommended for heavier developer/creator use | 128 GB floor; 256 GB recommended for high-end command use |
| storage posture | system/model/RAG/data/log/scratch | model/project/data/RAG/cache/scratch/media option | larger model/RAG/project/service/cache/media/expansion |
| PSU posture | sustained 3090-class headroom and connector correctness | robust 4090-class transient/connector/safety posture | strongest single-GPU 5090-class power/connector/circuit scrutiny |
| cooling/airflow posture | efficient sustained support-node cooling | high-performance GPU/CPU cooling and acoustics | highest single-GPU heat, airflow, room-heat, and acoustic scrutiny |
| case/enclosure posture | practical GPU fit and serviceability | large-GPU fit, connector room, peripheral expansion | next-generation GPU fit, high I/O/storage/network expansion |
| networking posture | reliable local/optional NAS | developer/media/NAS options | command/high-speed/NAS/monitoring options |
| media modifier sensitivity | moderate to high | high | high |
| runtime posture | Linux-first service/RAG | Linux-first development; creator path separate | Linux-first command; creator path separate |
| validation posture | strict bounded support-node sanity | deeper developer/runtime/workload checks | strictest single-GPU exact-GPU, runtime, workload, and placement checks |
| configurability boundary | avoid low quality and flagship overbuild | preserve one-4090 developer role | preserve one-5090 command role and highest validation needs |

## 11. GPU Anchor Escalation Model

The path moves from RTX 3090 class to RTX 4090 class to RTX 5090 class.

That progression increases scrutiny of:

- GPU dimensions, support, and service access
- power draw, transients, connectors, cable routing, and safety
- heat, intake, exhaust, room impact, and acoustics
- platform firmware and PCIe behavior
- driver/runtime compatibility
- workload expectations and validation depth

The progression is class-specific role fit, not generic rank.

VRAM, model fit, throughput, latency, and runtime support must not be inferred solely from class position.

## 12. CPU Posture Escalation Model

CPU posture should change according to:

- backend/service work and preprocessing
- RAG, indexing, embeddings, and data preparation
- development builds and toolchains
- creator/media modifiers
- agent/service concurrency and command responsiveness
- memory and I/O support
- power/thermal balance and supply posture

Avoid CPU bottlenecks that undermine the intended role.

Avoid overspending on CPU where the GPU remains the anchor and the role does not justify it.

micro emphasizes efficient sustained service; prime emphasizes developer responsiveness; core emphasizes command responsiveness and high concurrency.

## 13. Motherboard/Platform Posture Escalation Model

Platform posture should change according to:

- single-GPU slot quality, placement, mechanical support, and PCIe behavior
- M.2/storage count, lane sharing, and expansion
- memory capacity, topology, and future expansion
- USB4/high-speed I/O where applicable
- media, capture, audio, creator, 3D, and external-device expansion
- networking options and add-in constraints
- Linux-first firmware/device compatibility
- Windows-compatible path where required
- GPU dimensions, connectors, cooling, enclosure interaction, and serviceability
- monitoring and future validation requirements

One consumer board posture must not be assumed to fit all single-GPU classes.

Platform escalation must solve a class or workload requirement, not add prestige.

## 14. Memory Posture Escalation Model

Memory posture should change according to:

- role-fit capacity
- RAG/knowledge and vector-index workloads
- developer multitasking and service concurrency
- LoRA/fine-tuning support where workload-appropriate
- creator/media modifiers
- dataset preparation and project builds
- kit composition, module topology, and stability
- motherboard compatibility and expansion posture

Capacity does not replace stability.

Escalation must remain workload-driven rather than maximum-by-default.

## 15. Storage Posture Escalation Model

Storage posture should account for:

- OS/runtime drive role
- model storage
- RAG/vector/index storage
- datasets
- project/cache/scratch storage
- logs and experiment outputs
- media-library modifier
- backup/recovery posture
- NVMe thermal behavior
- M.2 lane interaction
- local expansion and NAS/network-storage dependency

micro emphasizes efficient role-fit growth, prime emphasizes developer/project/model throughput, and core emphasizes the largest single-GPU command/data expansion posture.

Exact devices, counts, capacities, interfaces, and filesystems remain future manifest decisions.

## 16. PSU Posture Escalation Model

PSU posture should change according to:

- exact future single-GPU class
- CPU, storage, cooling, networking, and accessory load
- connector and cable correctness
- transient behavior
- sustained-load operation
- safety margin and circuit context
- enclosure fit, routing, maintenance, and serviceability

One PSU class must not be assumed to fit all single-GPU builds.

Nameplate capacity alone does not establish suitability.

## 17. Cooling And Airflow Posture Escalation Model

Cooling and airflow should change according to:

- sustained AI workload heat
- increasing GPU size and heat by class
- CPU and mixed-load heat
- radiator placement and interaction with GPU intake
- direct intake access and recirculation control
- exhaust capacity
- fan quality, controls, filters, and maintenance
- storage/VRM cooling
- acoustic posture and intended placement
- serviceability and room-heat impact

Decorative cooling, RGB, or display features are not default selection reasons.

## 18. Case/Enclosure Posture Escalation Model

Enclosure posture should change according to:

- GPU length, height, thickness, support, and connector clearance
- radiator and fan placement
- intake/exhaust access
- cable routing and bend requirements
- storage placement and expansion
- networking and peripheral expansion
- serviceability and maintenance
- acoustic posture
- desk/office placement and room constraints

Enclosure selection must not be based only on appearance.

A larger enclosure is not automatically suitable without airflow, serviceability, and placement review.

## 19. Networking Posture Escalation Model

Networking posture should change according to:

- local-only workflows
- NAS/networked-storage workflows
- model, dataset, index, project, backup, and media movement
- service concurrency, collaboration, and monitoring
- integrated versus add-in interfaces
- available lanes and slots
- drivers, runtime, cabling, and validation

2.5GbE-class posture may be a baseline where appropriate; higher speed requires workload justification.

WiFi is convenience, not an infrastructure assumption.

Remote administration is not authorized unless separately reviewed and authorized.

## 20. Runtime And Validation Posture Escalation Model

Runtime and validation posture should change according to:

- Linux-first default
- Windows-compatible client-preference or toolchain path
- GPU generation and driver/runtime compatibility
- service, development, creator, command, and monitoring expectations
- model/workload validation scope
- storage, networking, capture, audio, and peripheral behavior
- thermal, power, acoustic, and placement risk
- burn-in/stability validation, if later authorized
- evidence depth and unresolved risk

prime requires deeper developer and creator-adjacent checks than micro.

core requires the strictest single-GPU checks because next-generation GPU behavior, command role, I/O, networking, and workload breadth create greater risk.

No production deployment claim is authorized without separate review.

## 21. Media Workload Modifier Impact Across The Single-GPU Path

| Class | Media modifier impact |
|---|---|
| micro blAIne | May add storage, NAS, capture/audio, networking, acoustic, or Windows-compatible needs; must not turn the support-node class into an unbounded creator workstation. |
| prime blAIne | Strongest natural creator/developer overlap in the path; high-speed I/O, capture/audio, storage, networking, acoustics, and Windows-compatible validation may materially shape the platform. |
| core blAIne | High-end creator/command overlap may justify substantial storage, networking, I/O, peripherals, acoustics, and separate runtime validation without changing class identity. |

Media modifiers do not replace GPU-first design.

## 22. Bounded Configurability Across The Single-GPU Path

| Class | Bounded dimensions | Boundary |
|---|---|---|
| micro blAIne | RAM, storage, networking, placement, acoustics, runtime, validation depth | Preserve efficient single-RTX-3090 support-node identity; avoid low quality and flagship overbuild. |
| prime blAIne | RAM, storage, I/O, creator peripherals, networking, acoustics, runtime, validation depth | Preserve single-RTX-4090 developer identity and role-fit performance. |
| core blAIne | RAM, storage, high-speed I/O, networking, monitoring, placement, acoustics, runtime, validation depth | Preserve single-RTX-5090 command identity and strictest single-GPU validation posture. |

Not every requested configuration is compatible, validated, appropriate, available, repeatable, or offerable.

Configurability does not authorize exact selection, pricing, procurement, sales, delivery, setup, support, warranty, or production deployment.

## 23. Candidate Parts Manifest Dependency

Future exact candidate parts manifests require separate authorization.

Each class manifest must resolve:

- exact GPU implementation within the class anchor
- CPU/platform pairing
- GPU slot, lanes, firmware, M.2, memory, networking, and peripheral behavior
- exact memory topology
- exact storage devices and role layout
- exact PSU, connectors, and cabling
- exact cooling, enclosure, fan, and airflow design
- networking and accessory needs
- Linux-first and any Windows-compatible posture
- validation scope and evidence
- substitutions, availability, supply, lifecycle, compatibility, thermal/power, and noise/space risks

A candidate manifest is not approval, pricing, procurement, sale-readiness, or Build Offering activation.

## 24. Non-Authorization Boundary

This artifact is not exact parts selection, a bill of materials, shopping list, pricing, purchase recommendation, procurement plan, hardware sales language, or Build Offering authorization.

It does not validate owner-owned parts or any future build.

It does not guarantee performance, model compatibility, workload fit, thermals, acoustics, reliability, runtime behavior, or production suitability.

No sale is authorized.

It does not authorize paid use, booking, quotes, proposals, contracts, hardware purchasing, delivery, installation, setup, software setup, driver setup, remote administration, managed IT, support obligations, warranty or repair responsibility, guarantees, public proof, testimonials, case studies, or production deployment.

Build Offering remains unauthorized.

## 25. Next Work

The next work is a separate single-GPU candidate-selection authorization review.

If exact research is authorized later, micro, prime, and core candidates should be evaluated against their own role-fit requirements, not inherited automatically along a generic rank ladder.

No exact parts, prices, purchase paths, procurement, sales, or Build Offering activation are created by this next-work statement.
