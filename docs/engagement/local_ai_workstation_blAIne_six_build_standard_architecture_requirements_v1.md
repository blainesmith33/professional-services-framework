# Local AI Workstation blAIne Six-Build Standard Architecture Requirements v1

## Status

Internal standard architecture requirements artifact.

No exact future parts are selected in this document.

## 1. Purpose

This artifact defines the standard architecture requirement posture for all six formal blAIne workstation classes before exact future parts are selected.

The owner-owned partial micro blAIne inventory path is parked and is not the standard baseline for this artifact.

## 2. Six-Build Architecture Design Rule

Every formal blAIne build class is GPU-first.

GPU-first design is universal across all formal blAIne classes.

Use-case fit is class-specific.

The GPU class anchors the build.

The intended role determines how CPU, platform, memory, storage, power, cooling, enclosure, networking, runtime, and validation architecture are shaped around that GPU.

The line is a family of GPU-first, role-fit local AI compute nodes with bounded configurability around intended use cases.

It must not be framed as good / better / best, generic customizable PCs, or unrestricted custom builds.

Standard parts should be selected because they satisfy workstation requirements, not because they are already owned.

## 3. Formal Build Class Table

| Class | GPU anchor | Role-fit identity | GPU layout |
|---|---|---|---|
| micro blAIne | single RTX 3090 | focused backend / LoRA / RAG / support node | efficient single-GPU |
| mini blAIne | dual RTX 3090 | main inference / multi-model local AI workstation | thermally and electrically demanding dual-GPU |
| prime blAIne | single RTX 4090 | premium single-GPU developer workstation | high-performance single-GPU |
| pro blAIne | dual RTX 4090 | high-performance dual-GPU AI workstation | high-power dual-GPU |
| core blAIne | single RTX 5090 | high-end single-GPU command workstation | strongest single-GPU posture |
| blAIne | dual RTX 5090 | flagship orchestration / infrastructure node | highest-scrutiny dual-GPU posture |

Dual-GPU class identity does not imply automatic combined VRAM, universal multi-GPU scaling, or application support.

## 4. Standard Architecture Category Model

| Category | Requirement meaning |
|---|---|
| GPU anchor | Defines class identity, GPU count, and the primary physical, power, thermal, and runtime constraint. |
| CPU posture | Defines coordination, responsiveness, service concurrency, data preparation, and platform capability needed around the GPU role. |
| motherboard/platform posture | Defines slots, lanes, spacing, memory support, storage connectivity, networking, firmware, I/O, and expansion. |
| memory posture | Defines class planning floor, recommended workload posture, stability priority, topology, and expansion needs. |
| storage posture | Defines system, model, dataset, RAG, project, service, log, scratch, media, archive, and backup roles. |
| PSU posture | Defines sustained capacity, transient headroom, connectors, cabling, safety, circuit context, and serviceability. |
| cooling posture | Defines CPU/GPU heat removal, radiator interaction, sustained-load behavior, acoustics, and maintenance. |
| case/enclosure posture | Defines physical fit, slot access, airflow paths, storage, cabling, placement, and service access. |
| airflow posture | Defines intake, GPU access, recirculation control, exhaust, fan control, filtration, and acoustic behavior. |
| networking posture | Defines local service, NAS, model/data movement, monitoring, interface, lane, driver, and cabling needs. |
| cabling/accessory posture | Defines power/signal correctness, GPU support, adapters, controllers, routing, strain, and access. |
| runtime posture | Defines Linux-first default, Windows-compatible preference path, driver/runtime assumptions, and OS-specific limits. |
| validation posture | Defines class-specific fit, detection, visibility, thermal, power, stability, runtime, workload, and evidence needs. |

## 5. Workload Modifier Model

Architecture requirements derive from:

- GPU class
- role-fit use case
- service concurrency
- model, dataset, RAG, project, and storage posture
- local-only, NAS, networked, or hybrid data movement
- physical placement, power, thermal, and acoustic limits
- media and creator workload modifiers
- runtime posture
- bounded configurability
- validation boundary

Image, video, audio, creator, capture, streaming, 3D, Unreal, Blender, NAS/network-storage, and large media-library workflows are workload modifiers.

They may alter motherboard/platform selection, PCIe slots and lanes, M.2/NVMe count, storage topology, USB4/high-speed external I/O, later-reviewed Thunderbolt-class needs, capture/audio expansion, high-speed networking, acoustics, physical clearance, and Windows-dependent workflow needs.

Media modifiers do not replace GPU-first design. They shape supporting architecture around the class anchor and role.

## 6. Runtime Posture Model

Linux-first is the default runtime posture.

Windows-compatible is a client-preference validation path.

OS/runtime posture does not create separate Windows/Linux product classes.

Windows compatibility is not identical runtime behavior.

Linux-first should lead serious local AI, container-native, service, multi-GPU, orchestration, and infrastructure-node planning.

Windows-compatible posture may be relevant for desktop, creator, GUI-heavy, capture, audio, hybrid, or Windows-dependent workflows and requires separate validation.

Runtime posture does not authorize software setup, driver setup, remote administration, managed IT, support obligations, warranty/repair responsibility, or production deployment.

## 7. micro blAIne Architecture Requirement Posture

### GPU anchor and intended role

- GPU anchor: single RTX 3090 class
- intended role: focused backend / LoRA / RAG / support node

### Supporting architecture emphasis

Use an efficient, stable single-GPU workstation/server posture for sustained utility, data preparation, embeddings, indexing, RAG, and support services.

The class should not be overbuilt into a flagship by default, but efficiency must not be achieved through low-quality power, platform, memory, storage, cooling, or networking.

### Category posture

- CPU posture: reliable service and data-preparation capability with sufficient I/O and memory support; flagship CPU positioning is not a default requirement
- motherboard/platform concern: one properly placed full-length GPU slot, stable single-GPU lanes, sufficient M.2, networking, memory support, and practical utility expansion
- memory posture: 64 GB planning floor; 128 GB recommended where RAG, indexes, datasets, local services, or multitasking justify it
- storage posture: NVMe-oriented system, model, RAG, dataset, log, and scratch roles with practical growth separation
- PSU posture: sustained single RTX 3090-class capacity with CPU, storage, connector, transient, and safety headroom
- cooling/airflow posture: direct GPU intake, stable CPU cooling, balanced exhaust, sustained-service operation, and maintainable acoustics
- case/enclosure posture: single-GPU clearance, cable space, storage, service access, and unobstructed airflow without assuming compact or silent placement
- networking posture: reliable local-service networking with expansion path where NAS or model/data movement requires it
- cabling/accessory posture: correct single-GPU power, GPU support, fan/control, storage, and serviceability accessories
- media modifier sensitivity: moderate to high when capture, storage, NAS, audio, or high-speed I/O expands the support-node role
- runtime posture: Linux-first service/RAG posture; Windows-compatible path only when use requires separate validation
- validation posture: single-GPU fit, boot/detection, thermals, power, airflow, memory/storage, networking, runtime, and bounded workload sanity
- bounded configurability notes: RAM, storage, networking, acoustics, placement, runtime, and validation depth may vary without changing the single-RTX-3090 identity

## 8. mini blAIne Architecture Requirement Posture

### GPU anchor and intended role

- GPU anchor: dual RTX 3090 class
- intended role: main inference / multi-model local AI workstation

### Supporting architecture emphasis

Dual-GPU physical spacing, usable PCIe lane behavior, PSU headroom, connector routing, and sustained simultaneous-load thermals are primary requirements.

The platform must preserve storage and networking needs after both GPUs occupy physical and electrical resources.

### Category posture

- CPU posture: dual-GPU coordination, inference, model comparison, RAG, development, and concurrent service capability
- motherboard/platform concern: two usable full-length slots with suitable spacing and lanes, plus retained M.2, networking, and service I/O
- memory posture: 128 GB planning floor; 256 GB recommended for multi-model, RAG plus inference, concurrent services, datasets, or heavier development
- storage posture: separated system, model, dataset, RAG, service, log, experiment, and active-work roles
- PSU posture: high-capacity dual RTX 3090-class posture with sustained load, transients, connectors, cable safety, and circuit review
- cooling/airflow posture: strong dual-GPU intake, spacing, exhaust, CPU cooling, recirculation control, and simultaneous-load validation
- case/enclosure posture: dual-GPU thickness and spacing, service access, cable routing, storage mounting, intake/exhaust paths, and maintenance clearance
- networking posture: multi-service networking with NAS/high-speed expansion where model/data movement requires it
- cabling/accessory posture: two-GPU power, support, spacing, controller, storage, and maintenance accessories with no unsafe connector assumptions
- media modifier sensitivity: high because capture, audio, storage, and networking may compete for remaining slots, lanes, airflow, and I/O
- runtime posture: Linux-first dual-GPU inference/service posture; Windows-compatible dual-GPU behavior requires separate validation
- validation posture: both-GPU detection, PCIe behavior, workload separation, simultaneous thermals/power, memory/storage, runtime, acoustics, and placement
- bounded configurability notes: storage, RAM, networking, placement, acoustics, runtime, and validation depth may vary only within a preserved dual-RTX-3090 architecture

## 9. prime blAIne Architecture Requirement Posture

### GPU anchor and intended role

- GPU anchor: single RTX 4090 class
- intended role: premium single-GPU developer workstation

### Supporting architecture emphasis

Use a strong single-GPU platform with high memory/storage posture, robust PSU/cooling posture, responsive development performance, practical peripheral I/O, and creator/media sensitivity where applicable.

### Category posture

- CPU posture: responsive development, builds, data preparation, RAG prototyping, local inference, and agent-workflow capability
- motherboard/platform concern: one high-performance GPU slot plus strong M.2, networking, USB/high-speed I/O, memory support, and developer expansion
- memory posture: 64 GB planning floor; 128 GB recommended for development tooling, RAG, services, datasets, creator work, or heavy multitasking
- storage posture: fast system, project, model, dataset, RAG, log, experiment, and scratch roles with useful separation
- PSU posture: sustained single RTX 4090-class capacity with connector correctness, transients, CPU/storage load, and safety headroom
- cooling/airflow posture: direct high-performance GPU intake, strong CPU cooling, connector clearance, balanced exhaust, and placement-appropriate acoustics
- case/enclosure posture: large-GPU clearance, support, cable bend space, radiator/fan fit, storage, peripheral expansion, and serviceability
- networking posture: developer-workstation networking with NAS/high-speed options when project, model, or media movement requires them
- cabling/accessory posture: high-power GPU connector, GPU support, fan/control, storage, and developer-peripheral requirements
- media modifier sensitivity: high for creator, capture, audio, 3D, Unreal, Blender, large libraries, and Windows-dependent applications
- runtime posture: Linux-first development posture; Windows-compatible creator/GUI path receives separate validation
- validation posture: fit/connectors, boot/detection, development runtime, thermals, power, memory/storage, peripherals, networking, acoustics, and workload sanity
- bounded configurability notes: RAM, storage, I/O, networking, creator peripherals, acoustics, runtime, and validation depth may vary while preserving one RTX 4090-class anchor

## 10. pro blAIne Architecture Requirement Posture

### GPU anchor and intended role

- GPU anchor: dual RTX 4090 class
- intended role: high-performance dual-GPU AI workstation

### Supporting architecture emphasis

Apply high scrutiny to platform class, PCIe spacing and lanes, power delivery, simultaneous-load thermals, airflow, cable routing, noise, maintenance, and remaining expansion.

### Category posture

- CPU posture: high-performance dual-GPU coordination, heavy inference, RAG plus inference plus agents, development, and parallel service operation
- motherboard/platform concern: two usable high-bandwidth slots with physical spacing and retained NVMe, networking, service I/O, firmware stability, and expansion
- memory posture: 128 GB planning floor; 256 GB recommended for heavy multi-service, dataset, parallel experimentation, and creator/developer workloads
- storage posture: substantial separated system, model, dataset, RAG, service, log, experiment, media, and high-throughput scratch roles
- PSU posture: very-high-capacity dual RTX 4090-class posture with connector, transient, sustained-load, circuit, cable-routing, and safety review
- cooling/airflow posture: aggressive controlled dual-GPU intake/exhaust, spacing, recirculation control, CPU/storage cooling, acoustics, and maintenance
- case/enclosure posture: dual large-GPU clearance, connector space, radiator/fan interaction, service access, storage, cable routing, and remaining add-in expansion
- networking posture: high-throughput service networking with NAS/high-speed options and careful add-in lane/slot planning
- cabling/accessory posture: dual high-power connectors, GPU support, fan/controller, storage, networking, and maintenance accessories
- media modifier sensitivity: very high because creator/capture/audio/storage/network additions compete for lanes, slots, power, airflow, and I/O
- runtime posture: Linux-first multi-GPU development/service posture; Windows-compatible behavior is separate and use-specific
- validation posture: both-GPU detection, PCIe behavior, workload separation, simultaneous thermals/power, connectors, memory/storage, runtime, peripherals, noise, and placement
- bounded configurability notes: supporting categories may vary only where dual-GPU spacing, lanes, power, thermals, serviceability, and role fit remain intact

## 11. core blAIne Architecture Requirement Posture

### GPU anchor and intended role

- GPU anchor: single RTX 5090 class
- intended role: high-end single-GPU command workstation

### Supporting architecture emphasis

Use the strongest single-GPU posture in the line, with high platform, storage, networking, runtime, responsiveness, serviceability, power/connector, thermal, and validation expectations.

### Category posture

- CPU posture: high-end command responsiveness, development, local inference, RAG, agent workflows, builds, and sustained service capability
- motherboard/platform concern: one next-generation high-bandwidth GPU slot plus substantial M.2, memory, networking, high-speed I/O, firmware, and expansion posture
- memory posture: 128 GB planning floor; 256 GB recommended for high-end local AI, RAG, agents, project builds, creator work, or heavy multitasking
- storage posture: substantial fast system, model, project, dataset, RAG, log, experiment, media, and working-data roles
- PSU posture: provisional next-generation single-GPU capacity with exact connector, transient, sustained-load, safety, and circuit review
- cooling/airflow posture: strong next-generation GPU intake, CPU/storage cooling, connector clearance, exhaust, acoustics, and sustained-load validation
- case/enclosure posture: next-generation GPU length/thickness/connector clearance, support, high-speed expansion, storage, airflow, cable space, and service access
- networking posture: command-workstation networking with high-speed/NAS options and strong driver/runtime posture
- cabling/accessory posture: next-generation power/connector, GPU support, cooling/control, storage, networking, and command-peripheral requirements
- media modifier sensitivity: high for creator, 3D, capture, storage, audio, large libraries, NAS, and high-speed external I/O
- runtime posture: Linux-first high-end command posture; Windows-compatible creator/GUI path separately validated
- validation posture: exact-GPU fit/connectors, boot/detection, command runtime, thermals, power, memory/storage, networking, I/O devices, acoustics, and placement
- bounded configurability notes: high-end RAM, storage, networking, I/O, acoustics, runtime, and validation options may vary without implying a second GPU or another class

## 12. blAIne Architecture Requirement Posture

### GPU anchor and intended role

- GPU anchor: dual RTX 5090 class
- intended role: flagship orchestration / infrastructure node

### Supporting architecture emphasis

Apply the highest scrutiny in the line to platform class, dual-GPU lanes and spacing, sustained power and circuit posture, thermals, serviceability, storage/networking expansion, runtime stability, monitoring, and validation depth.

### Category posture

- CPU posture: flagship dual-GPU coordination, orchestration, RAG plus inference plus agents, monitoring, development, and sustained service concurrency
- motherboard/platform concern: two next-generation high-bandwidth GPU slots with spacing plus retained NVMe, memory capacity, networking, monitoring, firmware stability, and service I/O
- memory posture: 256 GB planning floor; 256 GB or higher recommended with platform expansion headroom for orchestration, large datasets, RAG, and private AI lab work
- storage posture: the most substantial separated system, model, dataset, RAG, service, orchestration, log, experiment, media, and high-throughput scratch roles
- PSU posture: highest dual RTX 5090-class posture with exact power, connector, transient, sustained-load, chassis, circuit, safety, and serviceability review
- cooling/airflow posture: rigorous dual-GPU intake/exhaust, spacing, recirculation control, CPU/storage cooling, room-heat consideration, acoustics, monitoring, and maintenance
- case/enclosure posture: dual next-generation GPU clearance, connector/cable space, storage/networking expansion, service access, maintenance, and placement/circuit context
- networking posture: infrastructure-node networking with high-speed, NAS, monitoring, service, and ecosystem connectivity
- cabling/accessory posture: flagship dual-GPU power/connectors, support, airflow control, storage, networking, monitoring, and maintenance requirements
- media modifier sensitivity: very high when orchestration shares platform resources with large media, capture, creator, NAS, or high-speed I/O workloads
- runtime posture: Linux-first infrastructure/orchestration posture; Windows-compatible use is a separate preference path and not equivalent behavior
- validation posture: both-GPU fit/detection, PCIe behavior, workload separation, orchestration/runtime visibility, simultaneous thermals/power, memory/storage/networking, monitoring, noise, room heat, and placement
- bounded configurability notes: configurability is narrowest where it affects dual-GPU fit, power, thermals, lanes, runtime stability, monitoring, serviceability, or infrastructure role

## 13. Cross-Class Comparison Matrix

| Architecture dimension | micro blAIne | mini blAIne | prime blAIne | pro blAIne | core blAIne | blAIne |
|---|---|---|---|---|---|---|
| GPU anchor | single RTX 3090 | dual RTX 3090 | single RTX 4090 | dual RTX 4090 | single RTX 5090 | dual RTX 5090 |
| intended role | focused backend / LoRA / RAG / support | main inference / multi-model workstation | premium single-GPU development | high-performance dual-GPU AI work | high-end command workstation | flagship orchestration / infrastructure |
| CPU posture | stable service/data preparation | dual-GPU coordination and concurrency | responsive developer/build posture | heavy dual-GPU service/development | high-end command responsiveness | flagship orchestration and concurrency |
| motherboard/platform posture | one GPU plus practical NVMe/networking | dual usable slots plus retained service I/O | one high-performance GPU plus developer I/O | dual high-bandwidth slots plus retained expansion | strongest single-GPU I/O/expansion | highest dual-GPU, storage, network, monitoring posture |
| memory posture | 64 GB floor; 128 GB recommended for heavier use | 128 GB floor; 256 GB recommended for heavier use | 64 GB floor; 128 GB recommended for heavier use | 128 GB floor; 256 GB recommended for heavier use | 128 GB floor; 256 GB recommended for heavier use | 256 GB floor; 256 GB or higher with expansion headroom |
| storage posture | system/model/RAG/data/log/scratch | separated model/data/service/active work | fast system/project/model/scratch | substantial separated service/data/scratch | substantial command/project/model/data | most substantial orchestration/service/data/scratch |
| PSU posture | sustained single-3090 headroom | high-capacity dual-3090 plus circuit review | robust single-4090 connector/transient posture | very-high-capacity dual-4090 plus circuit review | provisional next-generation single-GPU | highest next-generation dual-GPU/circuit posture |
| cooling/airflow posture | direct single-GPU, sustained-service | strong simultaneous dual-GPU | strong high-performance single-GPU | aggressive controlled dual-GPU | strong next-generation single-GPU | rigorous flagship dual-GPU and room-heat posture |
| case/enclosure posture | practical single-GPU serviceability | dual-GPU spacing and service access | large-GPU developer expansion | dual large-GPU maintenance clearance | next-generation single-GPU and high I/O | dual next-generation GPU, storage/networking, maintenance |
| networking posture | reliable local service with expansion | multi-service/NAS option | developer/NAS option | high-throughput service/NAS option | command/high-speed option | infrastructure high-speed/NAS/monitoring |
| media modifier sensitivity | moderate to high | high | high | very high | high | very high |
| runtime posture | Linux-first service/RAG | Linux-first dual-GPU inference/service | Linux-first development | Linux-first dual-GPU development/service | Linux-first command | Linux-first infrastructure/orchestration |
| validation posture | single-GPU fit and sustained utility sanity | dual-GPU PCIe/power/thermal/work separation | high-performance developer/runtime sanity | high-scrutiny dual-GPU simultaneous load | next-generation single-GPU command/runtime | deepest dual-GPU orchestration/infrastructure posture |
| configurability boundary | avoid flagship overbuild; vary support categories | preserve dual-3090 fit and lanes | preserve one-4090 developer role | preserve dual-4090 fit/power/thermals | preserve one-5090 command role | narrow where dual-5090 infrastructure requirements are affected |

## 14. Motherboard/Platform Escalation Model

Escalate platform posture when:

- dual-GPU physical spacing requires two mechanically usable slots
- PCIe lane needs exceed a consumer-style single-GPU layout
- M.2/storage count, lane sharing, or add-in storage changes GPU or network behavior
- media, capture, audio, creator, 3D, or other expansion competes for slots and lanes
- NAS/network-storage dependence requires higher-speed integrated or add-in networking
- USB4/high-speed I/O or later-reviewed Thunderbolt-class workflows require specific platform support
- Linux-first versus Windows-compatible workflows change firmware, driver, device, or I/O requirements
- thermal and airflow constraints require different slot placement, form factor, or enclosure interaction
- future validation requires stable firmware, monitoring, device visibility, or repeatable topology

Platform escalation must solve a requirement. It is not a prestige upgrade.

Published slot count alone does not establish electrical lanes, usable spacing, or simultaneous-device behavior.

## 15. PSU Escalation Model

PSU posture escalates according to:

- single-GPU versus dual-GPU load
- GPU generation and exact future power behavior
- CPU, storage, cooling, networking, and accessory load
- transient and sustained-load headroom
- connector count, type, cable correctness, routing, and bend clearance
- simultaneous workload behavior
- safety margin and upstream circuit context
- enclosure compatibility and serviceability

One PSU class must not be assumed to work across all six builds.

Nameplate capacity alone is insufficient; exact later manifests and validation must resolve connector, transient, cable, circuit, thermal, and sustained-load posture.

## 16. Cooling And Airflow Escalation Model

Cooling and airflow posture escalates according to:

- single-GPU versus dual-GPU heat load
- GPU generation, dimensions, cooler behavior, and sustained AI workload heat
- CPU and mixed-load heat
- radiator placement and interaction with GPU intake/exhaust
- direct GPU intake access
- recirculation risk and exhaust path
- fan quality, pressure/flow role, controls, filters, and maintenance
- memory, storage, networking, and VRM cooling
- intended acoustic posture and placement
- serviceability and room-heat constraints

Decorative cooling, RGB, or display features are not default reasons for selection.

Cooling must be chosen for sustained behavior and repeatable validation.

## 17. Memory Posture Escalation Model

Memory posture escalates according to:

- role-fit capacity posture
- RAG, knowledge, vector, and index workloads
- multi-model and concurrent-service workflows
- LoRA/fine-tuning support where the exact workload justifies it
- creator/media application needs
- dataset preparation, builds, agents, orchestration, and multitasking
- stability priority, module topology, and motherboard compatibility
- future expansion posture and supply repeatability

Capacity does not replace stability testing.

Memory escalation must remain class- and workload-driven rather than a universal maximum.

## 18. Storage Posture Escalation Model

Storage posture escalates according to:

- OS/runtime storage
- model storage
- RAG/vector/index storage
- datasets
- scratch/cache/project storage
- services, logs, experiments, and orchestration data
- media-library storage
- endurance and sustained-write posture
- M.2/NVMe lane interaction and thermal posture
- local expansion posture
- backup/recovery responsibilities
- network-storage dependency

Higher classes and media modifiers may justify greater role separation, but this does not require one device per role.

Exact devices, counts, capacities, filesystems, and topology remain future manifest decisions.

## 19. Networking Posture Escalation Model

Networking posture escalates according to:

- local-only workflows
- NAS/networked storage dependence
- model, dataset, index, media, backup, and project movement
- service concurrency and monitoring
- 2.5GbE baseline posture versus justified higher-speed networking
- integrated versus add-in interface constraints
- available PCIe slots and lanes after GPU placement
- driver/runtime compatibility and cabling context

WiFi is a convenience path, not an infrastructure assumption.

Remote administration is not authorized unless separately reviewed and authorized.

Networking posture does not create security, throughput, uptime, or managed-service guarantees.

## 20. Runtime And Validation Posture Escalation Model

Runtime and validation posture escalates according to:

- Linux-first default requirements
- Windows-compatible client-preference path
- single-GPU versus dual-GPU driver/runtime behavior
- container, service, development, creator, orchestration, and monitoring expectations
- device, capture, audio, networking, and storage driver needs
- model/workload validation scope
- simultaneous-load and workload-separation needs
- burn-in/stability validation, if later authorized
- evidence depth and unresolved risk

Windows-compatible validation cannot be inferred from Linux-first results, and Linux-first behavior cannot be inferred from Windows results.

Validation depth is highest where dual-GPU, next-generation GPU, infrastructure, circuit, thermal, serviceability, and production-like expectations create greater risk.

No production deployment claim is authorized without separate review and authorization.

## 21. Media Workload Modifier Impact By Class

| Class | Media modifier impact |
|---|---|
| micro blAIne | May increase storage, NAS, networking, capture/audio I/O, acoustics, and Windows-compatible needs; must not turn the support node into an unbounded creator workstation. |
| mini blAIne | May compete with dual GPUs for slots, lanes, airflow, storage, and networking; platform feasibility must be rechecked. |
| prime blAIne | Strong creator/developer fit potential; may increase high-speed I/O, capture/audio, storage, networking, acoustics, and Windows-compatible validation. |
| pro blAIne | Very high conflict potential between dual GPUs and creator expansion; lanes, slots, cooling, power, noise, and storage topology require high scrutiny. |
| core blAIne | May justify high I/O, storage, networking, creator peripherals, acoustics, and Windows-compatible command-workstation validation. |
| blAIne | Must distinguish infrastructure duties from media duties; shared large-media/NAS/capture work can materially alter lanes, storage, networking, thermal, and runtime stability. |

Media modifiers shape supporting architecture but do not replace class GPU anchors.

## 22. Bounded Configurability Model By Class

| Class | Bounded configuration dimensions | Boundary |
|---|---|---|
| micro blAIne | RAM, storage, networking, placement, acoustics, runtime, validation depth | Preserve efficient single-RTX-3090 support-node identity; do not overbuild by default. |
| mini blAIne | RAM, storage, networking, enclosure, airflow, runtime, validation depth | Preserve dual-RTX-3090 spacing, lanes, power, thermals, and inference/multi-model role. |
| prime blAIne | RAM, storage, high-speed I/O, creator peripherals, networking, acoustics, runtime | Preserve single-RTX-4090 premium developer identity. |
| pro blAIne | RAM, storage, networking, enclosure, acoustics, runtime, validation depth | Preserve dual-RTX-4090 physical/electrical/thermal feasibility and high-performance role. |
| core blAIne | RAM, storage, networking, high-speed I/O, placement, runtime, validation depth | Preserve single-RTX-5090 command-workstation identity and next-generation validation needs. |
| blAIne | RAM, storage, networking, monitoring, enclosure, placement, runtime, validation depth | Preserve dual-RTX-5090 infrastructure feasibility; configurability narrows where stability or serviceability is affected. |

Not every requested configuration is compatible, validated, appropriate, available, repeatable, or offerable.

## 23. Candidate Parts Manifest Dependency

These architecture requirements are category-level postures.

Future exact candidate parts manifests require separate authorization and must resolve:

- exact GPU implementation within each class anchor
- exact CPU/platform pairing
- slot spacing, lanes, firmware, memory, M.2, networking, and add-in behavior
- exact RAM topology
- exact storage devices and role topology
- exact PSU/connectors/cabling
- exact cooling, enclosure, fan, and airflow design
- exact networking and accessory needs
- runtime and validation posture
- substitutions, unavailable parts, supply risk, and lifecycle handling
- compatibility, thermal/power, noise/space, validation, and claim risks

A manifest remains a candidate until separately reviewed. It is not procurement, pricing, sales, delivery, or Build Offering authorization.

## 24. Non-Authorization Boundary

This artifact is not exact parts selection, a bill of materials, shopping list, pricing, purchase recommendation, procurement plan, hardware sales language, or Build Offering authorization.

It does not validate owner-owned parts or any future build.

It does not guarantee performance, model compatibility, multi-GPU scaling, combined VRAM, runtime behavior, uptime, acoustics, thermal behavior, or production suitability.

It does not authorize paid use, booking, quotes, proposals, contracts, hardware purchasing, delivery, installation, setup, software setup, driver setup, remote administration, managed IT, support obligations, warranty or repair responsibility, guarantees, public proof, testimonials, case studies, or production deployment.

## 25. Next Work

The next work is a separate six-class candidate-selection authorization review.

If exact candidate research is authorized later, the work should proceed class by class against this architecture, starting with platform feasibility and risk before named supporting parts are treated as candidates.

No exact parts, prices, purchase paths, procurement, sales, or Build Offering activation are created by this next-work statement.
