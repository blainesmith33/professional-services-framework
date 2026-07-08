# Local AI Workstation blAIne Parts Requirement Matrix v1

## Status

Internal engagement planning artifact.

This matrix records requirement relationships only.

It is not pricing, a parts-shopping exercise, a bill of materials, a final parts manifest, procurement authorization, hardware sales authorization, or Local AI Workstation Build Offering authorization.

## 1. Purpose

This matrix relates the owner's original single-RTX-3090 baseline parts to equivalent requirement categories for each formal blAIne workstation class.

It is intended to identify what types of parts and supporting architecture are needed before exact future parts are selected.

The owner-provided exact parts appear only as provenance for the micro blAIne baseline candidate inventory.

No new exact part is selected in this artifact.

## 2. Owner-Provided Single-RTX-3090 Baseline Inventory

The following is the micro blAIne baseline candidate inventory.

These exact parts are recorded only because the owner already purchased or identified them for the original single-RTX-3090 baseline:

- CPU: AMD Ryzen 9 7900X 12-Core, 24-Thread Unlocked Desktop Processor
- CPU cooler: Lian Li Hydroshift II-C 360TL RGB Liquid CPU Cooler - 360mm AIO - 3X 120 RGB Fans - 2.1" IPS LCD Screen - 3 Control Mode - Flexible Tubes Clamp - LGA 1851/1700, AMD AM5/AM4 - Black (HS2LCD36TB)
- PSU: CORSAIR RM1000x ATX 3.1 PCIe 5.1 Ready Fully Modular 1000W Power Supply - Low-Noise, Cybenetics Gold Efficiency, Native 12V-2x6 Connector - Black
- Motherboard/platform: ASUS Prime X670E-PRO WiFi AMD X670 AM5 Ryzen Desktop 9000 8000 & 7000 ATX Motherboard with PCIe 5.0, Four M.2 Slots, DDR5 Slots, USB 3.2 Gen 2x2 Type-C, USB4 Support, WiFi 6E, and 2.5G Ethernet
- Case/enclosure: Lian Li Dynamic EVO XL - Up to 280mm E-ATX Motherboard - ARGB Lighting Strips - Up to 3X 420mm Radiator - Front and Side Tempered Glass Panels - Reversible Chassis - Cable Management (O11DEXL-X)
- Case fan ecosystem component: Lian Li UNI Fan SL-Infinity 140 Single Pack ARGB Fan Infinity Mirror Daisy-Chain Design Customizable Lighting Effects One Cable Connection Without Controller Black (UF-SLIN140-1B)

These parts are not final recommendations for all classes.

They are not final universal parts.

They are not final validated parts.

The inventory does not establish compatibility, sufficiency, scalability, or suitability for any class.

## 3. Universal Design Rule

Every formal blAIne build class is GPU-first.

GPU-first design is universal across all formal blAIne classes, while use-case fit is class-specific.

The GPU class anchors the build. The intended role determines how the supporting CPU/platform, PCIe layout, RAM, storage, PSU, cooling, enclosure, networking, cabling, runtime posture, and validation posture are shaped around that GPU.

Configurability is bounded. It applies to supporting architecture categories and does not replace class identity.

The classes are not a good / better / best ladder, generic customizable PCs, or unrestricted custom builds.

They are GPU-first, role-fit local AI compute nodes with bounded configurability around intended use cases.

## 4. Workload Modifier Model

Part requirements are driven by:

- GPU class
- role-fit use case
- workload modifiers
- runtime posture
- bounded configurability
- validation boundary

Workload modifiers include model storage, dataset size, RAG indexes, service concurrency, development tooling, noise and placement constraints, network dependence, and expansion requirements.

Media-production modifiers include:

- image workflows
- video workflows
- audio workflows
- creator workflows
- capture workflows
- streaming workflows
- 3D workflows
- Unreal workflows
- Blender workflows
- NAS and network-storage workflows
- large media-library workflows

These modifiers may change PCIe slot layout, PCIe lane behavior, M.2/NVMe count, storage topology, USB4 or other high-speed external I/O needs, Thunderbolt-class workflow needs if later reviewed, capture-card support, audio-interface support, 10GbE or other high-speed networking, acoustic posture, physical expansion clearance, and Windows-dependent creator workflow needs.

Media modifiers do not replace GPU-first design. They shape the supporting platform around the GPU-first class anchor and intended role-fit use case.

## 5. Parts Relationship Matrix

The original-baseline column records owner-provided context where applicable. All build-class equivalent columns state requirement categories only.

| Requirement category | Original single-RTX-3090 baseline | micro blAIne equivalent requirement | mini blAIne equivalent requirement | prime blAIne equivalent requirement | pro blAIne equivalent requirement | core blAIne equivalent requirement | blAIne equivalent requirement | Universal candidate? | Media modifier impact? | Dual-GPU risk? | Validation needed? |
|---|---|---|---|---|---|---|---|---|---|---|---|
| GPU anchor | Single RTX 3090 class anchor; exact board variant not provided | Single RTX 3090-class anchor | Dual RTX 3090-class anchor | Single RTX 4090-class anchor | Dual RTX 4090-class anchor | Single RTX 5090-class anchor | Dual RTX 5090-class anchor | No; defines class identity | Yes; workload mix affects supporting platform, not GPU-first rule | High for mini, pro, and blAIne; no automatic combined VRAM assumption | Exact dimensions, power, connectors, visibility, thermals, and workload posture |
| CPU category | AMD Ryzen 9 7900X 12-Core, 24-Thread Unlocked Desktop Processor | Stable single-GPU workstation/server-capable CPU category | Dual-GPU coordination and concurrent-service CPU category | Premium responsive developer-workstation CPU category | High-performance dual-GPU coordination CPU category | High-end command-workstation CPU category | Flagship orchestration and service-concurrency CPU category | Possible universal candidate pending validation only; not assumed scalable | High when encode, decode, creator, build, simulation, or ingest work is CPU-sensitive | Dual-GPU classes require lane, I/O, concurrency, and thermal review | Socket/platform fit, workload fit, memory support, I/O, thermals, and sustained behavior |
| Motherboard/platform category | ASUS Prime X670E-PRO WiFi AMD X670 AM5 Ryzen Desktop 9000 8000 & 7000 ATX Motherboard with PCIe 5.0, Four M.2 Slots, DDR5 Slots, USB 3.2 Gen 2x2 Type-C, USB4 Support, WiFi 6E, and 2.5G Ethernet | One usable full-length GPU slot plus NVMe, networking, and utility expansion | Two usable full-length GPU slots with electrical bandwidth, spacing, NVMe, and service I/O | One usable full-length GPU slot plus NVMe, networking, and developer I/O | Two usable full-length GPU slots with bandwidth, spacing, NVMe, networking, and service I/O | One high-bandwidth GPU slot plus substantial NVMe, networking, and command I/O | Two high-bandwidth GPU slots plus substantial NVMe, networking, monitoring, and service I/O | Not assumed scalable without review | High: capture, audio, storage, USB4, high-speed I/O, and networking can change platform choice | Critical: slot spacing, lane bifurcation, mechanical clearance, add-in-card loss, and M.2 lane interaction | Firmware, lanes, slot operation, GPU clearance, RAM support, storage, networking, and add-in devices |
| RAM category | Not owner-provided | 64 GB planning floor; 128 GB recommended posture for heavier work | 128 GB planning floor; 256 GB recommended posture for heavier work | 64 GB planning floor; 128 GB recommended posture for heavier work | 128 GB planning floor; 256 GB recommended posture for heavier work | 128 GB planning floor; 256 GB recommended posture for heavier work | 256 GB planning floor; 256 GB or higher recommended posture with expansion headroom | No exact memory is universal; category logic is reusable | High for large media libraries, 3D, creator applications, caching, and concurrent workflows | Dual-GPU service concurrency can increase memory demand and platform constraints | Capacity detection, platform support, module topology, stability, workload fit, and runtime behavior |
| Storage category | Not owner-provided | NVMe-oriented system, model, RAG, dataset, log, and scratch posture | Separated system, model, dataset, service, log, and active-work posture | Fast system, project, model, dataset, log, and scratch posture | Substantial separated system, model, dataset, service, log, and high-throughput scratch posture | Substantial system, model, project, dataset, log, and working-data posture | Most substantial separated system, model, dataset, service, orchestration, log, and scratch posture | Storage-role model may be universal; exact topology is not | High: media capacity, ingest, scratch, archive, NAS, endurance, and throughput can dominate | Dual-GPU platforms may reduce available M.2 or add-in storage options | Device detection, lane interaction, thermals, endurance posture, throughput sanity, filesystem, backup, and workload fit |
| PSU category | CORSAIR RM1000x ATX 3.1 PCIe 5.1 Ready Fully Modular 1000W Power Supply - Low-Noise, Cybenetics Gold Efficiency, Native 12V-2x6 Connector - Black | Sustained single RTX 3090-class capacity with CPU, storage, connector, transient, and safety headroom | High-capacity dual RTX 3090-class posture with connector, transient, circuit, and safety review | Sustained single RTX 4090-class capacity with connector, transient, and safety headroom | Very-high-capacity dual RTX 4090-class posture with connector, transient, circuit, and safety review | Provisional next-generation single-GPU capacity with connector, transient, and safety headroom | Highest dual RTX 5090-class planning posture with connector, transient, chassis, circuit, and safety review | Not assumed scalable without review | Moderate; added drives, capture devices, and peripherals affect total load | Critical: simultaneous load, connector count, cable routing, transients, circuit suitability, and heat | Exact GPU/CPU load, connectors, cable rules, transient behavior, sustained load, circuit, UPS, and thermals |
| Cooling category | Lian Li Hydroshift II-C 360TL RGB Liquid CPU Cooler - 360mm AIO - 3X 120 RGB Fans - 2.1" IPS LCD Screen - 3 Control Mode - Flexible Tubes Clamp - LGA 1851/1700, AMD AM5/AM4 - Black (HS2LCD36TB) | Single-GPU direct airflow plus sustained-service CPU cooling | Strong multi-GPU airflow, CPU cooling, exhaust, spacing, and simultaneous-load posture | Strong single-GPU developer-workstation airflow and CPU cooling | Aggressive multi-GPU airflow, CPU cooling, exhaust, spacing, and simultaneous-load posture | Strong next-generation single-GPU airflow and CPU cooling | Rigorous flagship multi-GPU airflow, CPU cooling, exhaust, cable routing, and maintenance posture | Possible universal candidate pending socket, enclosure, radiator, airflow, and serviceability validation | High where acoustic limits or sustained creator workloads change fan/radiator posture | Critical: GPU recirculation, restricted intake, radiator placement, exhaust, and maintenance access | Mounting, socket, radiator clearance, pump/fan behavior, GPU thermals, CPU thermals, acoustics, and sustained load |
| Case/enclosure category | Lian Li Dynamic EVO XL - Up to 280mm E-ATX Motherboard - ARGB Lighting Strips - Up to 3X 420mm Radiator - Front and Side Tempered Glass Panels - Reversible Chassis - Cable Management (O11DEXL-X) | Single-GPU clearance, airflow, service access, storage mounting, and cable space | Dual RTX 3090-class spacing, airflow paths, service access, storage, and cable routing | Large single RTX 4090-class clearance, airflow, service access, storage, and cable space | Dual RTX 4090-class spacing, airflow paths, maintenance access, storage, and cable routing | Next-generation single-GPU clearance, airflow, service access, storage, and cable space | Dual RTX 5090-class spacing, airflow, service access, storage, cable routing, and maintenance clearance | Not assumed scalable without review | High: capture cards, audio devices, storage, placement, acoustics, and external I/O affect enclosure needs | Critical: GPU thickness, slot spacing, power connectors, radiator interaction, intake, exhaust, and remaining expansion | Physical fit, orientation, GPU support, airflow, radiator/fan fit, cable bend, storage, noise, placement, and serviceability |
| Fan/airflow category | Lian Li UNI Fan SL-Infinity 140 Single Pack ARGB Fan Infinity Mirror Daisy-Chain Design Customizable Lighting Effects One Cable Connection Without Controller Black (UF-SLIN140-1B) | Direct GPU intake and balanced single-GPU exhaust category | High-volume dual-GPU intake, separation, and exhaust category | Direct high-performance single-GPU intake and balanced exhaust category | Aggressive dual-GPU intake, separation, and exhaust category | Strong next-generation single-GPU intake and exhaust category | Rigorous dual-GPU intake, separation, exhaust, monitoring, and maintenance category | Fan ecosystem may be a possible universal candidate pending quantity, controller, placement, and performance validation | High where acoustic targets, filters, radiator placement, or sustained media loads apply | Critical: quantity, placement, static pressure, recirculation, fan control, and obstruction | Fan detection/control, airflow direction, clearance, noise, GPU/CPU/storage thermals, and sustained load |
| Networking category | Motherboard baseline states WiFi 6E and 2.5G Ethernet; no separate adapter provided | Reliable local-service networking with expansion path | Multi-service networking with expansion path and possible high-speed option | Developer-workstation networking with peripheral and collaboration needs | High-throughput multi-service networking with expansion path | Command-workstation networking with high-speed option | Infrastructure-node networking with high-speed, NAS, monitoring, and ecosystem connectivity | Integrated baseline may be reusable only pending role and platform validation | High: NAS, shared media, ingest, remote storage, and large-library workflows may require 10GbE or other high-speed networking | Dual-GPU slot occupation can constrain add-in networking | Link behavior, drivers, throughput sanity, slot/lane availability, NAS path, Linux, and Windows-compatible behavior |
| Cabling/accessory category | Native PSU connector and case/fan ecosystem context only; no complete cable/accessory set provided | Single-GPU power, support, fan, storage, and serviceability accessories | Dual-GPU power, support, spacing, fan, storage, and serviceability accessories | High-power single-GPU connector, support, fan, storage, and developer-peripheral accessories | Dual high-power GPU connector, support, spacing, fan, storage, and serviceability accessories | Next-generation single-GPU connector, support, fan, storage, and command-peripheral accessories | Flagship dual-GPU connector, support, spacing, fan, storage, monitoring, and serviceability accessories | No; interface-specific and layout-dependent | High when capture, audio, external storage, high-speed I/O, or rack/desk placement adds interfaces | Critical: connector count, bend clearance, cable paths, supports, risers if considered, and service access | Connector compatibility, routing, strain, GPU support, controller needs, signal integrity, thermals, and access |
| OS/runtime posture | Not owner-provided | Linux-first service/RAG posture; Windows-compatible path requires separate validation | Linux-first dual-GPU inference/service posture; Windows-compatible path requires separate validation | Linux-first development posture; Windows-compatible creator/GUI path requires separate validation | Linux-first dual-GPU development/service posture; Windows-compatible path requires separate validation | Linux-first command-workstation posture; Windows-compatible path requires separate validation | Linux-first infrastructure/orchestration posture; Windows-compatible path requires separate validation | Runtime logic is universal; implementation is class- and use-case-specific | High for Windows-dependent creator applications, capture, audio, and device drivers | High: multi-GPU drivers, workload separation, application behavior, and device support | Firmware, drivers, GPU visibility, device support, containers/tools, workload visibility, and OS-specific behavior |
| Validation posture | Not owner-provided | Single-GPU fit, detection, boot, visibility, thermals, power, airflow, memory, storage, runtime, and basic workload sanity | Dual-GPU fit, detection, PCIe behavior, workload separation, thermals, power, airflow, memory, storage, runtime, and basic workload sanity | High-performance single-GPU fit, detection, thermals, power, development runtime, storage, memory, and basic workload sanity | Dual-GPU fit, detection, PCIe behavior, workload separation, thermals, power, connectors, runtime, storage, memory, and basic workload sanity | Next-generation single-GPU fit, connectors, detection, thermals, power, command runtime, storage, memory, and basic workload sanity | Flagship dual-GPU fit, detection, PCIe behavior, workload separation, orchestration visibility, thermals, power, connectors, storage, memory, and placement sanity | Validation categories are shared; criteria remain class- and use-case-specific | High: capture, audio, storage, network, creator software, acoustics, and sustained media workflows add checks | Highest for mini, pro, and blAIne | Yes; limited checks do not establish guarantees, proof, production readiness, warranty, support, or universal suitability |

## 6. Component Classification

These classifications apply to the owner-provided baseline categories only.

| Owner-provided baseline category | Classification | Interpretation |
|---|---|---|
| CPU | likely micro baseline candidate; single-GPU baseline candidate; not assumed scalable without review | Recorded for micro evaluation; CPU/platform fit must be reconsidered for dual-GPU coordination, media workloads, and higher class roles. |
| CPU cooler | likely micro baseline candidate; possible universal candidate pending validation; media modifier dependent | Socket, radiator, enclosure, fan, acoustic, serviceability, and sustained-load validation are required for every use. |
| PSU | likely micro baseline candidate; single-GPU baseline candidate; dual-GPU review required; not assumed scalable without review | Capacity label alone does not establish connector, transient, sustained-load, dual-GPU, circuit, or class suitability. |
| Motherboard/platform | likely micro baseline candidate; single-GPU baseline candidate; dual-GPU review required; media modifier dependent; runtime dependent; not assumed scalable without review | PCIe spacing and lanes, M.2 interaction, RAM support, networking, high-speed I/O, add-in cards, firmware, and OS behavior require workload-specific review. |
| Case/enclosure | likely micro baseline candidate; possible universal candidate pending validation; dual-GPU review required; media modifier dependent; not assumed scalable without review | Published dimensions do not establish complete GPU, connector, radiator, fan, storage, add-in-card, cable, airflow, or serviceability fit. |
| Case fan ecosystem component | likely micro baseline candidate; possible universal candidate pending validation; dual-GPU review required; media modifier dependent | One ecosystem component does not establish required quantity, placement, control, airflow, pressure, acoustic behavior, or thermal sufficiency. |

No classification is a compatibility determination, final recommendation, or authorization to use a part in a build.

## 7. Per-Class Requirement Summaries

### micro blAIne

- GPU anchor: single RTX 3090
- role-fit use case: focused backend / LoRA / RAG / support node
- likely inherited baseline categories: CPU, cooler, PSU, motherboard/platform, case/enclosure, and fan ecosystem are candidates for micro-specific evaluation
- class-specific equivalent review: exact GPU variant, RAM, storage, complete fan layout, networking needs, cabling/accessories, runtime, and validation tooling
- media modifier sensitivity: moderate to high where capture, creator, storage, NAS, audio, or high-speed I/O expands the support-node role
- dual-GPU risk: not applicable to class identity; adding a second GPU changes the class/architecture review
- OS/runtime considerations: Linux-first for service, RAG, container, and utility workloads; Windows-compatible path separately validated
- validation before exact selection: physical fit, boot/detection, single-GPU visibility, memory/storage visibility, thermals, power/cables, airflow, runtime visibility, and workload sanity

### mini blAIne

- GPU anchor: dual RTX 3090
- role-fit use case: main inference / multi-model local AI workstation
- likely inherited baseline categories: baseline category concepts may inform review; no owner-provided exact part is assumed inherited
- class-specific equivalent review: dual-GPU platform, slot spacing/lanes, CPU coordination, RAM, storage, high-capacity PSU posture, enclosure, airflow, networking, cabling, and runtime
- media modifier sensitivity: high because occupied slots and lanes can conflict with capture, audio, storage, and high-speed networking
- dual-GPU risk: high for fit, lanes, airflow, power, connectors, thermals, workload separation, and remaining expansion; VRAM is not assumed combined
- OS/runtime considerations: Linux-first dual-GPU posture; Windows-compatible multi-GPU and creator behavior requires separate validation
- validation before exact selection: both-GPU detection, PCIe behavior, simultaneous load, workload separation, thermals, power/cables, memory/storage, runtime, acoustics, and placement

### prime blAIne

- GPU anchor: single RTX 4090
- role-fit use case: premium single-GPU developer workstation
- likely inherited baseline categories: baseline cooler, case, fan ecosystem, and selected platform concepts may be evaluated; no exact item is presumed suitable
- class-specific equivalent review: GPU clearance/connectors, responsive CPU/platform, RAM, fast project/model storage, PSU posture, airflow, developer I/O, networking, and cabling
- media modifier sensitivity: high for creator applications, capture, audio, 3D, Unreal, Blender, large media libraries, and Windows-dependent workflows
- dual-GPU risk: not applicable to class identity; second-GPU intent requires a pro-class architecture review
- OS/runtime considerations: Linux-first development posture with a separately validated Windows-compatible creator/GUI path
- validation before exact selection: physical fit, connector clearance, boot/detection, development-runtime visibility, thermals, power, storage, memory, peripherals, and workload sanity

### pro blAIne

- GPU anchor: dual RTX 4090
- role-fit use case: high-performance dual-GPU AI workstation
- likely inherited baseline categories: requirement concepts only; no owner-provided exact part is assumed inherited
- class-specific equivalent review: high-lane dual-GPU platform, CPU coordination, RAM, substantial storage, very-high-capacity PSU posture, enclosure, aggressive airflow, networking, cabling, and runtime
- media modifier sensitivity: very high where capture, creator, 3D, storage, audio, or high-speed networking competes for lanes, slots, cooling, and I/O
- dual-GPU risk: critical for physical fit, lanes, connectors, power, circuit, thermals, workload separation, and expansion; VRAM is not assumed combined
- OS/runtime considerations: Linux-first multi-GPU development/service posture; Windows-compatible application and device behavior requires separate validation
- validation before exact selection: both-GPU detection, PCIe behavior, simultaneous load, connectors, thermals, power/circuit posture, memory/storage, runtime, expansion devices, acoustics, and placement

### core blAIne

- GPU anchor: single RTX 5090
- role-fit use case: high-end single-GPU command workstation
- likely inherited baseline categories: baseline enclosure, cooling, fan, and platform concepts may be evaluated; next-generation GPU behavior prevents inheritance assumptions
- class-specific equivalent review: exact GPU dimensions/connectors/power, high-end platform, RAM, substantial storage, provisional PSU class, enclosure, cooling, networking, cabling, and command-workstation I/O
- media modifier sensitivity: high for creator, 3D, capture, storage, NAS, audio, and high-speed external I/O workflows
- dual-GPU risk: not applicable to class identity; second-GPU intent requires flagship blAIne architecture review
- OS/runtime considerations: Linux-first command-workstation posture with separately validated Windows-compatible creator/GUI needs
- validation before exact selection: exact-GPU fit, connector behavior, boot/detection, thermals, power, command runtime, memory/storage, I/O devices, acoustics, and placement

### blAIne

- GPU anchor: dual RTX 5090
- role-fit use case: flagship orchestration / infrastructure node
- likely inherited baseline categories: requirement concepts only; no owner-provided exact part is assumed inherited
- class-specific equivalent review: flagship dual-GPU platform, CPU coordination, high-capacity/expandable RAM, most substantial storage posture, highest PSU posture, enclosure, rigorous airflow, high-speed networking, monitoring, cabling, and runtime
- media modifier sensitivity: very high where orchestration shares the platform with large media, NAS, capture, creator, or high-speed I/O workloads
- dual-GPU risk: critical and unresolved until exact GPUs are known; includes dimensions, spacing, lanes, connectors, circuit, heat, workload separation, maintenance, and remaining expansion; VRAM is not assumed combined
- OS/runtime considerations: Linux-first infrastructure/orchestration posture; Windows-compatible use is a separate preference path and not identical behavior
- validation before exact selection: both-GPU fit/detection, PCIe behavior, simultaneous load, orchestration visibility, workload separation, connectors, power/circuit, thermals, memory/storage, networking, monitoring, acoustics, room heat, and placement

## 8. Storage/RAM Configurability Model

Storage and RAM are bounded configuration dimensions. Their postures do not change the GPU-defined class identity.

### RAM posture

The following capacities are inherited from the recorded hardware architecture requirements and remain planning postures, not exact kit selections:

| Class | Baseline posture | Recommended posture | Expanded posture |
|---|---|---|---|
| micro blAIne | 64 GB planning floor | 128 GB for heavier RAG, indexes, datasets, local services, or multitasking | Above recommended posture only when workload and platform review justify it |
| mini blAIne | 128 GB planning floor | 256 GB for multi-model, concurrent-service, RAG plus inference, dataset, or development work | Above recommended posture only when workload, platform, module topology, and stability review justify it |
| prime blAIne | 64 GB planning floor | 128 GB for development tooling, RAG, services, datasets, or multitasking | Above recommended posture only when creator/developer workload and platform review justify it |
| pro blAIne | 128 GB planning floor | 256 GB for heavy multi-service, RAG plus inference plus agents, datasets, or parallel experiments | Above recommended posture only when workload, platform, module topology, and stability review justify it |
| core blAIne | 128 GB planning floor | 256 GB for high-end local AI, RAG, agents, project builds, or heavy multitasking | Above recommended posture only when command-workstation workload and platform review justify it |
| blAIne | 256 GB planning floor | 256 GB or higher with expansion headroom for orchestration, service concurrency, large datasets, RAG, or private AI lab work | Higher platform-supported posture only after workload, module topology, expansion, and stability review |

Final capacity, module count, speed, timings, error-correction posture, compatibility, and stability remain exact-manifest and validation decisions.

### Storage posture

| Posture | Requirement meaning |
|---|---|
| Baseline | NVMe-oriented system and active-work storage sufficient to separate critical operating-system needs from expected model/data growth where practical. |
| Recommended | Deliberate role separation among system, models, projects, datasets, RAG indexes, services, logs, and scratch work according to class and workload. |
| Expanded | Additional capacity, devices, tiers, endurance, archive, backup, NAS/network storage, or high-throughput scratch roles justified by workload modifiers and platform lanes. |

Storage posture does not select exact drives, capacities, counts, vendors, interfaces, RAID layouts, filesystems, endurance ratings, backup products, or network-storage systems.

## 9. Motherboard/Platform Decision Modifiers

The motherboard/platform requirement should be reconsidered when any of the following changes:

- dual-GPU physical spacing, thickness, support, connector clearance, or service access
- PCIe slot count, electrical lane allocation, bifurcation, generation, or simultaneous-device behavior
- M.2/NVMe count, lane sharing, storage topology, endurance posture, or add-in storage
- media, capture, audio, creator, 3D, Unreal, Blender, streaming, or other expansion needs
- NAS or network-storage dependence, including 10GbE or other high-speed networking
- USB4 or other high-speed external I/O needs
- Thunderbolt-class workflow needs, if later reviewed
- Linux-first device, firmware, driver, container, and local-AI workflow requirements
- Windows-compatible creator, GUI, capture, audio, peripheral, and driver requirements
- RAM floor, recommended posture, module topology, future expansion, or stability needs
- enclosure, radiator, fan, GPU, cable, and add-in-card physical interactions
- sustained thermal, airflow, acoustic, power, circuit, and placement constraints
- firmware, boot, detection, runtime, workload, evidence, or future validation requirements

A platform name or feature list is not enough to establish fit. Slot placement, electrical behavior, device interactions, physical clearance, firmware, OS support, and workload-specific validation must be reviewed together.

## 10. Next Required Work

The next step after this matrix is class-by-class candidate parts research or candidate parts-manifest drafting, but only after deciding whether exact parts selection is authorized.

That later work would need to:

- preserve the GPU-first class anchor and role-fit use case
- apply workload and media modifiers
- resolve platform, RAM, storage, PSU, cooling, enclosure, networking, and cabling dependencies
- define substitute and unavailable-parts handling
- remain within procurement, pricing, sales, delivery, setup, support, warranty, repair, proof, guarantee, and production-deployment boundaries
- define class-specific validation needs before any compatibility or suitability conclusion

This matrix does not authorize that later work.

## Authorization State

Local AI Workstation Planning Review remains PUBLICATION-ACTIVE WITH BOUNDARY CONDITIONS and LIMITED PUBLIC INQUIRY-ACTIVE WITH BOUNDARY CONDITIONS.

Planning Review remains limited to planning, fit-check, and boundary-screening unless later separately authorized.

Local AI Workstation Build Offering remains a separate candidate track and remains unauthorized.

Paid use, pricing, booking, quotes, proposals, contracts, procurement, hardware purchasing, hardware sales, delivery, installation, setup, software setup, driver setup, remote administration, managed IT, support obligations, warranty and repair responsibility, guarantees, public proof, testimonials, case studies, and production deployment remain unauthorized.
