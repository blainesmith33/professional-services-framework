# Local AI Workstation blAIne Dual-GPU Path Requirement Depth v1

## Status

Internal architecture requirement-depth artifact.

No exact future parts are selected here.

## 1. Purpose

This artifact deepens the architecture requirement posture for the formal dual-GPU blAIne path before exact candidate parts are selected.

It covers mini blAIne, pro blAIne, and blAIne only.

The owner-owned partial micro blAIne inventory path is parked and is not the baseline for this artifact.

## 2. Dual-GPU Path Design Rule

Every formal blAIne build class is GPU-first.

GPU-first design is universal across all formal blAIne classes.

Use-case fit is class-specific.

The GPU class anchors the build.

The intended role determines how supporting architecture is shaped around that GPU.

A dual-GPU build is not a single-GPU build with another card added. Two GPUs change physical spacing, electrical lanes, power delivery, heat stacking, airflow, enclosure, cabling, serviceability, expansion, runtime, and validation.

The dual-GPU path is not a good / better / best ladder.

The path must not be framed as generic customizable PCs or unrestricted custom builds.

Standard parts should be selected because they satisfy workstation requirements, not because they are already owned.

Two GPUs must not be represented as automatically combining into one VRAM pool.

## 3. Formal Dual-GPU Class Table

| Class | GPU anchor | Role-fit identity | Design position |
|---|---|---|---|
| mini blAIne | dual RTX 3090 | main inference / multi-model local AI workstation | serious dual-GPU inference and multi-model workstation |
| pro blAIne | dual RTX 4090 | high-performance dual-GPU AI workstation | high-performance dual-GPU development and service workstation |
| blAIne | dual RTX 5090 | flagship orchestration / infrastructure node | flagship dual-GPU infrastructure-class node |

Class position describes role, not generic quality rank.

## 4. Shared Dual-GPU Architecture Model

| Category | Shared dual-GPU requirement |
|---|---|
| GPU anchor | Two class-defining GPUs drive platform, spacing, lanes, power, thermals, runtime, and validation. |
| CPU posture | Support host-side coordination, preprocessing, services, development, creator modifiers, and concurrency without displacing GPUs as the anchor. |
| motherboard/platform posture | Provide a genuinely dual-GPU-capable platform with suitable slots, lanes, spacing, memory, storage, networking, firmware, I/O, and expansion. |
| PCIe lane posture | Record actual electrical lane behavior for both GPU slots and interactions with M.2, networking, storage, and add-in devices. |
| PCIe slot spacing posture | Provide physical spacing for GPU width, intake, connectors, supports, adjacent devices, and maintenance access. |
| memory posture | Match multi-model, RAG, service, development, creator, stability, topology, and expansion needs. |
| storage posture | Support OS/runtime, models, RAG/indexes, datasets, projects, services, logs, scratch, media, backup, and growth. |
| PSU posture | Match simultaneous dual-GPU sustained load, transients, connectors, cabling, safety margin, enclosure fit, and serviceability. |
| circuit/power-delivery posture | Consider upstream circuit capacity, sustained draw, transient behavior, distribution, monitoring, and authorized electrical review. |
| cooling posture | Remove simultaneous GPU/CPU/storage heat with controlled recirculation, acoustics, room-heat awareness, and maintenance. |
| case/enclosure posture | Preserve dual-GPU fit, slot access, connector clearance, airflow, storage, cabling, expansion, placement, and service access. |
| airflow posture | Provide direct intake access to both GPUs, separation where possible, exhaust, filtration, fan control, and heat-stack management. |
| cabling/accessory posture | Provide correct GPU power, strain relief, routing, supports, fan/control, storage, networking, and signal accessories. |
| serviceability posture | Preserve inspection, cleaning, replacement, cable access, GPU removal, fan/filter access, and documented maintenance. |
| networking posture | Support model/data movement, NAS, services, monitoring, and infrastructure needs without consuming unavailable slots or lanes. |
| runtime posture | Preserve Linux-first default and a separately validated Windows-compatible preference path, including multi-GPU behavior. |
| validation posture | Apply dual-GPU fit, detection, lane, thermal, power, stability, workload-separation, runtime, acoustic, and evidence checks. |

## 5. Workload Modifier Model

Dual-GPU architecture is shaped by:

- GPU pair and intended role
- whether workloads are separated, concurrent, or explicitly multi-GPU capable
- model, dataset, RAG, service, development, orchestration, and creator workloads
- local versus NAS/networked storage
- physical placement, circuit, power, thermal, acoustic, and room-heat constraints
- runtime/toolchain and driver behavior
- media workload modifiers
- bounded configurability
- validation scope

Image, video, audio, creator, capture, streaming, 3D, Unreal, Blender, NAS/network-storage, and large media-library workflows are workload modifiers.

They may compete with two GPUs for slots, lanes, storage, networking, I/O, airflow, power, and physical clearance.

Media modifiers shape supporting architecture around the GPU anchor; they do not replace class identity.

## 6. Runtime Posture Model

Linux-first is the default runtime posture.

Windows-compatible is a client-preference validation path.

OS/runtime posture does not create separate Windows/Linux product classes.

Windows compatibility is not identical runtime behavior.

Linux-first should lead serious multi-GPU, container, inference, service, orchestration, monitoring, and infrastructure-node planning.

Runtime review must distinguish GPU visibility, workload separation, concurrent independent use, and any explicitly supported multi-GPU behavior.

Windows-compatible posture may be relevant for creator, GUI-heavy, capture, audio, hybrid, or Windows-dependent workflows and requires separate multi-GPU validation.

Runtime posture does not authorize software setup, driver setup, remote administration, managed IT, support, warranty, repair, or production deployment.

## 7. mini blAIne Requirement Depth

### GPU anchor and role

- GPU anchor: dual RTX 3090 class
- role: main inference / multi-model local AI workstation
- design emphasis: serious dual-GPU inference and multi-model local AI workstation

mini blAIne should avoid low-quality parts and must not be treated as merely a larger micro blAIne.

It must not be framed as simply better than micro; it occupies a different role-fit position.

### CPU posture

The CPU should support dual-GPU coordination, model serving, RAG, data preparation, development tools, concurrent services, and multi-model workflows without unnecessary flagship positioning.

Priorities include memory support, I/O stability, host-side coordination, service concurrency, sustained operation, and balanced power/thermals.

### Motherboard, PCIe lane, and spacing posture

The platform should provide:

- two mechanically usable full-length GPU slots
- documented electrical lane behavior for both GPU slots
- spacing that accounts for exact future GPU width, intake, connectors, supports, and removal
- stable simultaneous GPU operation
- retained M.2/storage, networking, and service I/O after GPU installation
- role-appropriate memory support
- Linux-first firmware/device compatibility
- practical maintenance access

x16-length slots are not evidence of dual-GPU suitability.

Lane sharing, bifurcation, slot disablement, M.2 interactions, add-in networking, physical obstruction, and airflow must be reviewed together.

### Memory posture

The planning floor is 128 GB.

The recommended posture is 256 GB where multi-model workflows, RAG plus inference, concurrent services, datasets, or heavier development justify it.

Final capacity, kit composition, topology, compatibility, expansion, and stability remain later decisions.

### Storage posture

Storage should support:

- OS/runtime
- model libraries
- RAG/vector/index data
- datasets and projects
- service data and logs
- experiment outputs
- cache/scratch
- future role-fit expansion

Practical separation of system, model, dataset, and active-work roles is preferred where justified.

### PSU and circuit posture

The PSU posture should support sustained dual RTX 3090-class operation with CPU, storage, fans, simultaneous-load transients, connector count/correctness, cable routing, safety, and service headroom.

Circuit and upstream power posture must be considered before sustained-load validation.

Nameplate capacity alone does not establish suitability.

### Cooling, airflow, enclosure, and serviceability posture

The system should provide intake access to both GPUs, controlled heat stacking, strong exhaust, adequate CPU/storage/VRM cooling, maintainable filters, fan control, and placement-appropriate acoustics.

The enclosure must support both GPU widths, slot spacing, connectors, supports, radiator/fan interaction, storage, cable routing, and removal without unsafe disassembly.

Cooling must be designed for sustained dual-GPU AI workloads rather than gaming-only or decorative assumptions.

### Cabling and networking posture

Power cables must be correct for each future GPU, routed without unsafe bends or strain, kept clear of fans/intakes, supported, and documented.

Networking should support multi-service operation, model/data movement, and optional NAS use. Higher-speed networking should be justified and must not conflict with GPU lanes, spacing, or cooling.

### Runtime and validation posture

Linux-first validation should cover both-GPU visibility, PCIe behavior, driver/runtime stability, workload separation, concurrent service behavior, memory/storage/networking, simultaneous thermals/power, connectors, acoustics, and placement.

Windows-compatible validation applies only where relevant and must remain separate.

Validation must not assume combined VRAM or universal multi-GPU application support.

### Media sensitivity and bounded configurability

Media sensitivity is high because capture, audio, storage, NAS, high-speed networking, and I/O may compete with both GPUs for slots, lanes, power, cooling, and access.

RAM, storage, networking, enclosure, acoustics, runtime, and validation depth may vary only while preserving dual-RTX-3090 spacing, lanes, power, thermals, and role.

## 8. pro blAIne Requirement Depth

### GPU anchor and role

- GPU anchor: dual RTX 4090 class
- role: high-performance dual-GPU AI workstation
- design emphasis: high-performance dual-GPU local AI workstation with stricter platform, power, thermal, and validation posture than mini

pro blAIne must not be framed as simply better than mini; it occupies a different role-fit position.

### CPU posture

The CPU should support heavy dual-GPU coordination, local inference, RAG plus inference plus agents, demanding development, parallel services, data preparation, and creator modifiers where applicable.

Selection should avoid host-side bottlenecks while preserving the GPUs as the anchor.

### Motherboard, PCIe lane, and spacing posture

The platform should provide:

- two high-quality mechanically usable GPU slots
- documented lane allocation and simultaneous electrical behavior
- spacing for large high-power GPUs, intake, connectors, supports, and service access
- retained M.2/storage, networking, high-speed I/O, and service expansion
- strong memory topology and firmware posture
- Linux-first compatibility and separately reviewed Windows-compatible needs
- media/capture/audio/creator expansion feasibility where applicable

Large GPUs may block adjacent slots, intakes, headers, M.2 cooling, or add-in expansion. Physical, electrical, thermal, and service review must occur together.

### Memory posture

The planning floor is 128 GB.

The recommended posture is 256 GB where larger multi-model workflows, heavy services, RAG plus inference plus agents, datasets, parallel experimentation, development, or creator/media work justify it.

Final kit topology, compatibility, expansion, and stability remain later decisions.

### Storage posture

Storage should support:

- OS/runtime and development tools
- larger model libraries
- RAG/vector/index data
- datasets and projects
- service and agent data
- logs and experiments
- high-throughput cache/scratch
- optional media-heavy working data
- backup and growth

M.2 lane interaction, NVMe thermals, endurance, and remaining expansion receive high scrutiny.

### PSU and circuit posture

The PSU posture should support sustained dual RTX 4090-class operation with correct connectors, simultaneous transients, CPU/storage load, safety margin, cable routing, enclosure fit, circuit posture, and serviceability.

One dual-3090 power posture must not be inherited without exact review.

### Cooling, airflow, enclosure, and serviceability posture

The system should address large GPU size, high heat stacking, direct intake for both GPUs, recirculation, exhaust capacity, CPU/storage cooling, radiator interaction, fan quality, room heat, acoustics, and maintenance.

The enclosure must provide dual large-GPU clearance, connector and cable space, supports, storage, high-speed expansion, filters, and access for removal and inspection.

### Cabling and networking posture

Dual high-power cable routing requires connector correctness, bend clearance, strain relief, intake avoidance, replaceability, labeling, and documented PSU-port mapping.

High-throughput networking and NAS may be justified for model/data movement and services but must be checked against lanes, slots, cooling, drivers, and cabling.

### Runtime and validation posture

Linux-first validation should cover both-GPU visibility, lane behavior, workload separation, supported multi-GPU behavior, heavy service/development runtime, memory/storage/networking, simultaneous thermal soak, power/transients, connectors, stability, acoustics, and placement.

Windows-compatible creator/toolchain behavior requires separate validation.

Workload-fit, thermal, runtime, and stability checks should be stronger than mini because the role and GPU power/size constraints are broader.

### Media sensitivity and bounded configurability

Media sensitivity is very high because creator/capture/audio/storage/network additions compete with two large GPUs for lanes, slots, cooling, power, I/O, and service access.

Supporting categories may vary only where dual-RTX-4090 physical, electrical, thermal, power, runtime, serviceability, and role requirements remain intact.

## 9. blAIne Requirement Depth

### GPU anchor and role

- GPU anchor: dual RTX 5090 class
- role: flagship orchestration / infrastructure node
- design emphasis: flagship dual-GPU infrastructure-class local AI node with the highest platform, power, thermal, storage, networking, runtime, serviceability, and validation expectations

blAIne is the flagship orchestration/infrastructure node, not a generic luxury PC.

It must not be framed as simply better than pro.

### CPU posture

The CPU should support flagship dual-GPU coordination, orchestration, model serving, RAG plus inference plus agents, monitoring, development, data preparation, sustained multi-service operation, and applicable media modifiers.

The infrastructure role may justify the strongest host platform in the line, but the GPUs remain the anchor.

### Motherboard, PCIe lane, and spacing posture

The platform should use the strictest dual-GPU posture:

- two next-generation mechanically usable GPU slots
- documented lane allocation and stable simultaneous electrical behavior
- strict spacing for exact GPU width, intake, connectors, supports, and maintenance
- substantial memory support and expansion
- retained NVMe/storage, high-speed networking, monitoring, and service I/O
- firmware stability and device visibility
- Linux-first infrastructure compatibility
- separately reviewed Windows-compatible needs where relevant
- future validation instrumentation and maintenance access

PCIe lane and slot spacing review must be the strictest in the product line.

### Memory posture

The planning floor is 256 GB.

The recommended posture is 256 GB or higher with platform expansion headroom for orchestration, large RAG/knowledge workloads, service concurrency, datasets, monitoring, development, or private AI lab use.

Final topology, compatibility, expansion, and stability remain later decisions.

### Storage posture

Storage should support:

- OS/runtime and infrastructure tooling
- the largest model-library posture in the line
- RAG/vector/index data
- datasets and projects
- orchestration, service, and monitoring data
- logs and experiments
- high-throughput cache/scratch
- optional media-library roles
- backup, recovery, expansion, and network-storage integration

System, model, dataset, service, log, and scratch separation should be considered without assuming one device per role.

### PSU and circuit posture

The PSU and circuit posture should support sustained dual RTX 5090-class operation with the strongest dual-GPU headroom, connector, cable, transient, safety, circuit, distribution, monitoring, enclosure, and serviceability expectations.

Final posture remains provisional until exact future GPU power and connector behavior are reviewed.

### Cooling, airflow, enclosure, and serviceability posture

The system should address the highest dual-GPU heat stacking, intake, exhaust, room heat, acoustics, storage/VRM cooling, monitoring, filtration, placement, and sustained infrastructure-style operation.

The enclosure must preserve next-generation dual-GPU fit, connectors, supports, storage/networking expansion, cable routing, inspection, replacement, and maintenance access.

Serviceability is a first-order architecture requirement, not a later convenience.

### Cabling and networking posture

Dual next-generation GPU power routing requires strict connector correctness, bend clearance, strain relief, airflow protection, replaceability, labeling, inspection access, and documentation.

Infrastructure networking may require high-speed links, NAS, monitoring, service segmentation, and ecosystem connectivity, subject to lanes, slots, drivers, cabling, runtime, and validation.

WiFi is not an infrastructure assumption.

### Runtime and validation posture

Linux-first infrastructure validation should cover both-GPU visibility, PCIe behavior, workload separation, supported multi-GPU behavior, orchestration/services/monitoring, memory/storage/networking, simultaneous thermal soak, sustained power/circuit observations, connectors, stability, acoustics, room heat, placement, maintenance, and evidence depth.

Windows-compatible use remains a separate preference path and not equivalent behavior.

blAIne requires the strictest dual-GPU validation posture before any future manifest approval or sale-readiness work.

### Media sensitivity and bounded configurability

Media sensitivity is very high when orchestration shares resources with large media, capture, creator, NAS, audio, or high-speed I/O workloads.

Configurability is narrowest where dual-RTX-5090 fit, lanes, power, circuit, thermals, runtime stability, monitoring, serviceability, or infrastructure role is affected.

## 10. Dual-GPU Path Comparison Matrix

| Architecture dimension | mini blAIne | pro blAIne | blAIne |
|---|---|---|---|
| GPU anchor | dual RTX 3090 | dual RTX 4090 | dual RTX 5090 |
| intended role | main inference / multi-model workstation | high-performance dual-GPU AI workstation | flagship orchestration / infrastructure |
| CPU posture | dual-GPU coordination and concurrent inference/services | heavy dual-GPU development, inference, and services | flagship orchestration, monitoring, and service concurrency |
| motherboard/platform posture | genuine dual-GPU plus retained storage/networking | high-end dual-GPU plus high I/O/creator expansion | strictest dual-GPU plus storage/networking/monitoring expansion |
| PCIe lane posture | documented both-slot behavior and M.2/add-in interactions | high scrutiny for both GPUs plus retained high-speed devices | strictest lane allocation for GPUs, storage, networking, monitoring |
| PCIe slot spacing posture | fit two 3090-class GPUs with intake/service access | fit two large 4090-class GPUs with connector/thermal access | fit two next-generation 5090-class GPUs with maximum scrutiny |
| memory posture | 128 GB floor; 256 GB recommended for heavier use | 128 GB floor; 256 GB recommended for heavier use | 256 GB floor; 256 GB or higher with expansion headroom |
| storage posture | model/data/RAG/service/active-work separation | larger service/data/project/high-throughput scratch | largest orchestration/service/data/log/scratch/network integration |
| PSU posture | high-capacity dual-3090 sustained/transient posture | very-high-capacity dual-4090 sustained/transient posture | highest dual-5090 provisional power posture |
| circuit/power-delivery posture | review sustained draw and upstream suitability | high scrutiny for sustained draw, transients, and circuit | strictest circuit, distribution, monitoring, and placement posture |
| cooling/airflow posture | strong dual-GPU intake/exhaust and heat-stack control | aggressive controlled dual-GPU cooling and acoustics | rigorous flagship heat-stack, room-heat, monitoring, maintenance |
| case/enclosure posture | dual-GPU spacing, cable routing, service access | dual large-GPU connector/airflow/maintenance clearance | dual next-generation GPU plus infrastructure expansion/serviceability |
| cabling/serviceability posture | correct dual power, supports, routing, access | high-power dual cabling, strain relief, labels, replaceability | strictest documented connectors, inspection, replacement, maintenance |
| networking posture | multi-service/NAS option | high-throughput services/NAS option | infrastructure high-speed/NAS/monitoring/ecosystem |
| media modifier sensitivity | high | very high | very high |
| runtime posture | Linux-first dual-GPU inference/service | Linux-first high-performance dual-GPU | Linux-first infrastructure/orchestration |
| validation posture | dual-GPU lanes, thermals, power, workload separation | deeper thermal soak, runtime, power, stability | strictest orchestration, circuit, thermal, runtime, serviceability |
| configurability boundary | preserve dual-3090 feasibility and role | preserve dual-4090 fit/power/thermals | narrow where dual-5090 infrastructure stability is affected |

## 11. GPU Anchor Escalation Model

The path moves from dual RTX 3090 class to dual RTX 4090 class to dual RTX 5090 class.

That progression increases scrutiny of:

- total GPU dimensions and service access
- VRAM behavior assumptions
- simultaneous power, transients, connectors, cables, and circuit posture
- heat stacking, intake, exhaust, room impact, and acoustics
- platform firmware and PCIe behavior
- driver/runtime stability and workload separation
- validation depth

The progression is class-specific role fit, not generic rank.

No class implies automatic combined VRAM or universal multi-GPU scaling.

## 12. CPU Posture Escalation Model

CPU posture should change according to:

- host-side dual-GPU coordination
- preprocessing, RAG, indexing, embeddings, and data preparation
- development and creator modifiers
- multi-service operation, monitoring, and orchestration
- memory and I/O support
- sustained concurrency and power/thermal balance

Avoid host-side bottlenecks where the intended dual-GPU workload needs coordination.

Avoid CPU overspending where the GPUs remain the anchor.

Flagship infrastructure roles may justify stronger host platform posture than inference-workstation roles.

## 13. Motherboard/Platform Posture Escalation Model

Platform posture should change according to:

- genuinely dual-GPU-capable platform class
- actual lane behavior and simultaneous slot operation
- slot spacing and mechanical access
- M.2/storage expansion and lane sharing
- USB4/high-speed I/O where applicable
- media, capture, audio, creator, and external-device expansion
- networking options and add-in constraints
- Linux-first firmware/device compatibility
- Windows-compatible path where needed
- GPU dimensions, connectors, cooling, enclosure, and maintenance interaction
- monitoring and future validation requirements

One consumer board posture must not be assumed to fit all dual-GPU classes.

## 14. PCIe Lane And Slot Spacing Escalation Model

x16-length slots are not enough to claim dual-GPU suitability.

Review must establish:

- actual electrical lanes available to each installed GPU
- simultaneous slot behavior, bifurcation, and firmware support
- M.2, storage, networking, and add-in interactions
- center-to-center slot spacing
- exact future GPU width, height, length, and support
- intake clearance for both GPUs
- connector and cable clearance
- adjacent-slot blockage
- removal, inspection, and maintenance access

Bandwidth, thermals, and physical access must be considered together.

Larger GPUs may block slots or airflow paths even where electrical lanes exist.

## 15. Memory Posture Escalation Model

Memory posture should change according to:

- role-fit capacity
- RAG/knowledge and vector-index workloads
- multi-model workflows
- service concurrency and orchestration
- developer multitasking
- creator/media modifiers
- datasets and data preparation
- kit composition, topology, and stability
- motherboard compatibility and expansion posture

Capacity does not replace stability.

Escalation must remain workload-driven rather than maximum-by-default.

## 16. Storage Posture Escalation Model

Storage posture should account for:

- OS/runtime drive role
- model storage
- RAG/vector/index storage
- datasets
- project/cache/scratch storage
- service/log separation for flagship and infrastructure roles
- experiments and monitoring data
- media-library modifier
- backup/recovery posture
- NVMe thermal behavior and M.2 lane interaction
- local expansion
- network-storage integration where applicable

Exact devices, counts, capacities, interfaces, and filesystems remain future manifest decisions.

## 17. PSU And Circuit Posture Escalation Model

PSU and circuit posture should change according to:

- exact future dual-GPU class
- CPU, storage, cooling, networking, and accessory load
- connector count and cable correctness
- simultaneous transient behavior
- sustained-load operation
- safety margin
- PSU-to-GPU cable mapping
- enclosure fit, routing, inspection, and serviceability
- upstream circuit and power-delivery posture
- monitoring and stop conditions for later validation

One PSU class must not be assumed to fit all dual-GPU builds.

Nameplate capacity alone does not establish suitability.

Electrical work or circuit certification is not authorized by this artifact.

## 18. Cooling And Airflow Posture Escalation Model

Cooling and airflow should change according to:

- sustained AI workload heat
- dual-GPU heat stacking
- increasing GPU size and heat by class
- direct intake access to both GPUs
- radiator placement and interaction with GPU intake
- recirculation control and exhaust path
- fan quality, controls, filters, and maintenance
- CPU, memory, storage, VRM, and networking cooling
- acoustic posture and intended placement
- room-heat impact
- serviceability and monitoring

Decorative cooling, RGB, or display features are not default selection reasons.

## 19. Case/Enclosure Posture Escalation Model

Enclosure posture should change according to:

- dual-GPU length, height, thickness, support, and slot spacing
- connector clearance and cable bends
- radiator and fan placement
- intake/exhaust access
- storage and networking expansion
- cabling routes
- inspection, GPU removal, cleaning, and maintenance
- acoustic posture
- desk, office, lab, or infrastructure placement
- room and circuit context

Enclosure selection must not be based only on appearance.

A large enclosure is not automatically dual-GPU suitable.

## 20. Cabling And Serviceability Posture Escalation Model

Cabling and serviceability should account for:

- separate GPU power-cable routing
- 12VHPWR / 12V-2x6 style cable correctness where applicable
- connector seating and inspection
- bend clearance and strain relief
- airflow-obstruction avoidance
- cable provenance and PSU compatibility
- GPU support and anti-sag needs
- fan, pump, controller, storage, and networking cabling
- labeling and documentation
- access for cleaning, replacement, and troubleshooting

The architecture must permit safe inspection and replacement without unnecessary disassembly or hidden connector stress.

## 21. Networking Posture Escalation Model

Networking posture should change according to:

- local inference and multi-service workflows
- NAS/networked-storage dependence
- model, dataset, index, project, backup, and media movement
- orchestration, monitoring, service segmentation, and ecosystem connectivity
- integrated versus add-in interfaces
- lanes and slots remaining after both GPUs
- drivers, runtime, cabling, and validation

2.5GbE-class posture may be a baseline where appropriate; higher speed requires workflow justification.

WiFi is convenience, not an infrastructure assumption.

Remote administration is not authorized unless separately reviewed and authorized.

## 22. Runtime And Validation Posture Escalation Model

Runtime and validation posture should change according to:

- Linux-first default
- Windows-compatible client-preference or toolchain path
- GPU generation and driver/runtime compatibility
- both-GPU visibility
- workload separation and concurrent independent use
- explicitly supported multi-GPU runtime behavior
- model/workload validation
- storage, networking, capture, audio, and peripheral behavior
- thermal soak / sustained-load validation
- power, connector, circuit, acoustic, room-heat, and placement risk
- burn-in/stability validation, if later authorized
- evidence depth and unresolved risk

pro requires stronger dual-GPU workload, thermal, runtime, and stability checks than mini.

blAIne requires the strictest dual-GPU validation because infrastructure role, next-generation GPU behavior, circuit, networking, monitoring, and sustained-service expectations create greater risk.

No production deployment claim is authorized without separate review.

## 23. Media Workload Modifier Impact Across The Dual-GPU Path

| Class | Media modifier impact |
|---|---|
| mini blAIne | Capture, audio, storage, NAS, and networking may compete with both GPUs for slots, lanes, cooling, power, and access; platform feasibility must be rechecked. |
| pro blAIne | Very high conflict potential between two large GPUs and creator expansion; high-speed I/O, storage, networking, acoustics, and Windows-compatible validation may materially change the platform. |
| blAIne | Infrastructure duties must be separated from media duties; large-media/NAS/capture work can materially change lanes, storage, networking, power, thermal, runtime, and serviceability requirements. |

Media modifiers do not replace GPU-first design.

## 24. Bounded Configurability Across The Dual-GPU Path

| Class | Bounded dimensions | Boundary |
|---|---|---|
| mini blAIne | RAM, storage, networking, enclosure, airflow, placement, acoustics, runtime, validation depth | Preserve dual-RTX-3090 spacing, lanes, power, thermals, and inference/multi-model role. |
| pro blAIne | RAM, storage, networking, high-speed I/O, enclosure, acoustics, runtime, validation depth | Preserve dual-RTX-4090 physical/electrical/thermal feasibility and high-performance role. |
| blAIne | RAM, storage, networking, monitoring, enclosure, placement, acoustics, runtime, validation depth | Preserve dual-RTX-5090 infrastructure feasibility; narrow options where stability or serviceability is affected. |

Not every requested configuration is compatible, validated, appropriate, available, repeatable, or offerable.

Configurability does not authorize exact selection, pricing, procurement, sales, delivery, setup, support, warranty, or production deployment.

## 25. Candidate Parts Manifest Dependency

Future exact candidate parts manifests require separate authorization.

Each class manifest must resolve:

- exact GPU implementations within the class anchor
- CPU/platform pairing
- actual PCIe lanes, slot spacing, firmware, and simultaneous behavior
- M.2, storage, networking, and add-in interactions
- exact memory topology
- exact storage devices and role layout
- exact PSU, connectors, cables, and circuit assumptions
- exact cooling, enclosure, fan, and airflow design
- cabling, supports, accessories, and service procedures
- networking and monitoring needs
- Linux-first and any Windows-compatible posture
- validation scope and evidence
- substitutions, availability, supply, lifecycle, compatibility, thermal/power, noise/space, and serviceability risks

A candidate manifest is not approval, pricing, procurement, sale-readiness, or Build Offering activation.

## 26. Non-Authorization Boundary

This artifact is not exact parts selection, a bill of materials, shopping list, pricing, purchase recommendation, procurement plan, hardware sales language, or Build Offering authorization.

It does not validate owner-owned parts or any future build.

It does not guarantee performance, model compatibility, combined VRAM, multi-GPU scaling, workload fit, thermals, acoustics, reliability, runtime behavior, or production suitability.

No sale is authorized.

It does not authorize paid use, booking, quotes, proposals, contracts, hardware purchasing, delivery, installation, setup, software setup, driver setup, remote administration, managed IT, support obligations, warranty or repair responsibility, guarantees, public proof, testimonials, case studies, or production deployment.

Build Offering remains unauthorized.

## 27. Next Work

The next work is a separate dual-GPU candidate-selection authorization review.

If exact research is authorized later, platform feasibility should be established before exact supporting candidates are treated as viable for mini, pro, or blAIne.

No exact parts, prices, purchase paths, procurement, sales, or Build Offering activation are created by this next-work statement.
