# Local AI Workstation blAIne Standard Parts Philosophy v1

## Status

Internal product-line planning artifact.

## 1. Purpose

This artifact defines the standard parts philosophy for the official blAIne workstation line.

It establishes how future candidate parts should be evaluated without selecting exact new parts.

The official standard posture is requirement-driven, not inventory-driven.

## 2. Standard Parts Philosophy

Standard blAIne parts should be selected because they satisfy the GPU-first architecture, class-specific role, workload modifiers, runtime posture, bounded configuration range, physical constraints, sustained-load expectations, supply posture, and validation needs.

Existing owner inventory does not define the standard.

The standard should be repeatable enough to evaluate, document, validate, maintain, substitute responsibly, and explain without turning the line into unrestricted custom PC work.

## 3. GPU-First Selection Rule

Every formal blAIne build class is GPU-first.

GPU-first design is universal across all formal blAIne classes.

The GPU class anchors the build.

CPU/platform, PCIe layout, RAM, storage, PSU, cooling, enclosure, networking, cabling, runtime posture, and validation needs must derive from the GPU anchor and intended workload role.

The GPU must not be treated as another interchangeable item in a generic PC configuration.

## 4. Role-Fit Selection Rule

Use-case fit is class-specific:

- micro blAIne: focused backend / LoRA / RAG / support node
- mini blAIne: main inference / multi-model local AI workstation
- prime blAIne: premium single-GPU developer workstation
- pro blAIne: high-performance dual-GPU AI workstation
- core blAIne: high-end single-GPU command workstation
- blAIne: flagship orchestration / infrastructure node

Supporting parts must fit the role as well as the GPU class.

The classes must not be framed as good / better / best.

## 5. Bounded Configurability Rule

Configurability applies to supporting architecture categories, not to replacing class identity.

Bounded categories may include RAM posture, storage capacity and layout, networking, enclosure/placement constraints, cooling/acoustic posture, runtime posture, and validation depth if later authorized.

Not all requested configurations are necessarily compatible, validated, appropriate, available, repeatable, or offerable.

The product line is not generic customizable PCs and is not unrestricted custom builds.

## 6. Professional Workstation Parts Standard

For blAIne, "best" means:

- sustained-load stability
- thermally sane operation
- serviceability
- quiet-enough operation for intended placement
- enough PCIe/storage/networking for workload
- Linux-first compatibility
- low unnecessary software/support burden
- reliable supply/channel posture
- repeatable validation
- class-appropriate fit

These standards apply together. No single marketing specification establishes workstation suitability.

## 7. What "Do Not Skimp" Means

"Do not skimp" means do not save cost by compromising a class requirement or creating avoidable risk in:

- power capacity, connectors, transient headroom, or electrical safety posture
- motherboard lanes, slot spacing, memory support, storage expansion, or networking
- GPU clearance, support, cooling, exhaust, cable routing, or service access
- sustained-load thermal behavior
- RAM stability and workload-appropriate capacity
- storage endurance, thermal posture, role separation, or data protection planning
- component provenance, supply reliability, or replacement feasibility
- runtime compatibility and validation repeatability

It does not authorize unnecessary spending, decorative excess, or parts selected only for prestige.

## 8. What "Not Always Most Expensive" Means

"Best" does not mean:

- most expensive by default
- flashiest by default
- RGB/LCD-heavy by default
- gaming-first by default
- inventory-driven by default
- unrestricted custom PC by default

A less expensive candidate may be preferable when it meets the class requirement with better stability, serviceability, acoustic behavior, supply continuity, lower support burden, or more repeatable validation.

A more expensive candidate is justified only by a requirement, risk reduction, workload modifier, or lifecycle advantage.

## 9. Component Selection Criteria

Future candidate evaluation should consider:

- class GPU count, dimensions, power, connectors, and cooling behavior
- role-fit workload and concurrency
- CPU coordination and responsiveness needs
- motherboard slot spacing, electrical lanes, lane sharing, firmware, and expansion
- RAM floor, recommended posture, module topology, stability, and expansion
- system, model, dataset, RAG, project, service, log, scratch, archive, and backup storage roles
- PSU sustained capacity, transients, connectors, cabling, safety, and circuit posture
- enclosure fit, airflow paths, filters, support, placement, and maintenance access
- cooling capacity, airflow map, fan control, acoustic posture, and serviceability
- networking throughput, drivers, NAS dependence, and add-in constraints
- cabling, accessories, GPU support, controller needs, and signal integrity
- Linux-first runtime compatibility and Windows-compatible validation needs
- media modifiers
- supply/channel reliability, substitutions, lifecycle, and repeatability
- validation method, evidence, limits, and rescope triggers

These are selection criteria, not exact parts selections.

## 10. Class-Specific Parts Posture

### micro blAIne

GPU anchor: single RTX 3090.

Parts quality should emphasize stable sustained backend operation, adequate single-GPU power and airflow, practical serviceability, reliable memory and NVMe posture, network reliability, and low unnecessary support burden.

The focused support-node role does not justify weak power, thermal, storage, or memory choices, but it also does not require flagship positioning without a workload reason.

### mini blAIne

GPU anchor: dual RTX 3090.

Parts quality should emphasize two-GPU physical spacing, usable electrical lanes, simultaneous-load power and thermals, connector safety, chassis serviceability, memory capacity, substantial model/data storage, and multi-service networking.

Dual-GPU constraints take precedence over reusing a single-GPU platform.

### prime blAIne

GPU anchor: single RTX 4090.

Parts quality should emphasize developer responsiveness, sustained high-performance single-GPU operation, connector and clearance safety, fast project/model storage, peripheral I/O, serviceability, and placement-appropriate acoustics.

Creator or GUI-heavy modifiers may justify a separately validated Windows-compatible posture without changing class identity.

### pro blAIne

GPU anchor: dual RTX 4090.

Parts quality should emphasize high-lane platform design, dual-GPU clearance, aggressive but controlled airflow, very-high-capacity power posture, connector and circuit review, substantial RAM/storage, high-speed networking, and maintenance access.

Media or add-in-card requirements must be evaluated against lanes and physical expansion remaining after both GPUs.

### core blAIne

GPU anchor: single RTX 5090.

Parts quality should emphasize next-generation power and connector review, high-end command responsiveness, substantial memory and storage, strong cooling, future-facing I/O, serviceability, and repeatable validation after exact GPU behavior is known.

No earlier single-GPU standard is assumed to transfer automatically.

### blAIne

GPU anchor: dual RTX 5090.

Parts quality should emphasize flagship dual-GPU coordination, physical and electrical platform suitability, highest sustained power and thermal scrutiny, memory expansion, substantial separated storage roles, high-speed networking, monitoring, serviceability, circuit/placement review, and repeatable infrastructure-node validation.

No standard part may be inherited merely because it worked in a lower or single-GPU class.

## 11. Motherboard/Platform Standard

The standard platform must be selected around GPU count and dimensions, usable PCIe slots and lanes, RAM posture, M.2/NVMe interactions, networking, add-in requirements, firmware, enclosure fit, and runtime compatibility.

Published slot count alone is insufficient. Electrical behavior, spacing, lane sharing, GPU obstruction, remaining expansion, and firmware/device behavior require review.

Media, capture, audio, storage, high-speed networking, USB4/high-speed external I/O, and any later-reviewed Thunderbolt-class needs may change the platform requirement.

## 12. PSU Standard

The standard PSU posture must account for GPU and CPU sustained load, transient behavior, connector count and correctness, cable routing, storage and peripherals, safety headroom, supply quality, enclosure fit, and circuit context.

Nameplate wattage alone is insufficient.

Dual-GPU and next-generation classes require class-specific power, connector, thermal, and circuit review.

## 13. Case/Enclosure Standard

The standard enclosure must support GPU dimensions and thickness, connector clearance, motherboard form factor, radiator and fan placement, intake and exhaust paths, storage, add-in cards, cable routing, GPU support, filters, service access, maintenance, and intended placement.

Decorative features do not establish workstation fit.

An enclosure is not universal merely because a component can physically be inserted.

## 14. Cooling And Airflow Standard

The standard cooling posture must support sustained GPU, CPU, memory, storage, and service workloads within class-appropriate thermal and acoustic limits.

Selection must consider airflow direction, intake restriction, exhaust capacity, recirculation, radiator interaction, fan control, filters, room heat, ambient conditions, and maintenance.

Quiet-enough means appropriate for the intended placement after validation; it does not mean silent.

## 15. RAM Standard

RAM should follow the recorded class planning floors and recommended postures, then be adjusted only for workload fit and platform support.

Selection must consider capacity, module topology, compatibility, stability, expansion, runtime behavior, and supply repeatability.

Capacity alone does not establish stability or suitability.

## 16. Storage Standard

Storage should be selected by role: operating system, models, datasets, RAG indexes, projects, services, logs, scratch, media, archive, and backup.

Selection must consider capacity, endurance, sustained behavior, thermals, lane interactions, serviceability, data protection, NAS/network-storage dependence, and replacement posture.

Storage is bounded-configurable and workload-driven; it does not redefine class identity.

## 17. Networking Standard

Networking should match local service, model/data transfer, NAS, media, collaboration, monitoring, and infrastructure needs.

Selection must consider integrated versus add-in placement, available lanes and slots, driver/runtime support, throughput sanity, cabling context, and supply repeatability.

High-speed networking is a requirement when the workload justifies it, not a prestige default.

## 18. Runtime Standard

Linux-first is the default runtime posture.

Windows-compatible is a client-preference validation path.

OS/runtime posture does not create separate Windows/Linux product classes.

Windows compatibility is not identical runtime behavior.

Runtime selection should minimize unnecessary software and support burden while preserving the intended workload and device requirements.

Runtime posture does not authorize software setup, driver setup, remote administration, managed IT, support obligations, warranty or repair responsibility, or production deployment.

## 19. Media Workload Modifier Standard

Image, video, audio, creator, capture, streaming, 3D, Unreal, Blender, NAS/network-storage, and large media-library workflows are workload modifiers.

They may change:

- motherboard/platform selection
- PCIe slot layout and lane behavior
- M.2/NVMe count and storage topology
- USB4 and other high-speed external I/O
- Thunderbolt-class workflow needs, if later reviewed
- capture-card and audio-interface support
- high-speed networking
- acoustic posture
- physical expansion clearance
- Windows-dependent creator workflow needs

Media modifiers do not replace GPU-first design. They shape supporting architecture around the GPU-first class anchor and role-fit use case.

## 20. Validation Dependency

No candidate part becomes a standard merely because its specifications appear sufficient.

Standardization depends on class-specific review and repeatable validation of applicable physical fit, boot/detection, GPU visibility, PCIe behavior, memory/storage visibility, thermals, power/cables, fan/airflow behavior, runtime visibility, device behavior, basic workload sanity, and evidence boundaries.

Limited validation does not establish performance guarantees, model compatibility, production readiness, warranty, support, or universal suitability.

## 21. Relationship To Owner-Owned Prototype Parts

The owner's existing single-RTX-3090 inventory may be evaluated as a personal prototype, internal validation unit, demonstration unit, discounted first-client candidate, later resale/used-part disposition candidate, or unsuitable-for-client-sale outcome.

That disposition path is separate from this standard philosophy.

Owner-owned parts may provide prototype learning, but they do not define the standard micro blAIne configuration and do not transfer to other classes by default.

Any future discounted first-client path remains candidate-only and requires separate authorization, validation, disclosure, and boundary review.

## 22. Non-Authorization Boundary

This philosophy is not a parts list, exact parts selection, bill of materials, shopping list, pricing, purchase recommendation, procurement plan, hardware sales language, or Build Offering authorization.

It does not authorize paid use, booking, quotes, proposals, contracts, hardware purchasing, delivery, installation, setup, software setup, driver setup, remote administration, managed IT, support obligations, warranty or repair responsibility, guarantees, public proof, testimonials, case studies, or production deployment.

The Local AI Workstation Build Offering remains a separate candidate track and remains unauthorized.

## 23. Next Work

The next standard-line step is to decide whether class-by-class exact candidate parts selection is authorized.

If authorized later, candidate manifests should apply this philosophy and the existing architecture, matrix, validation, and claim boundaries.

The owner prototype should be evaluated only through its separate disposition path.
