# Local AI Workstation blAIne Hardware Architecture Requirements v1

Status: Internal hardware architecture requirements artifact.

Current governing catalog: docs/services/professional_services_catalog_v22.md

Current remote checkpoint: ac2f0c09d7895860647d69d3a88cf6c41e2259db

## Purpose

This artifact derives hardware architecture requirements for the formal blAIne local AI workstation build classes from the committed workload assumptions.

This artifact sits after workload assumptions and before exact parts manifests.

This artifact is for internal product-line planning, future parts-manifest preparation, future build validation boundary review, and future Build Offering composition-model review.

This artifact does not authorize the Local AI Workstation Build Offering.

This artifact does not select exact parts.

This artifact does not create parts manifests.

This artifact is not public sales copy.

This artifact does not create pricing, purchase language, quote language, proposal language, contract language, warranty language, procurement terms, or installation/setup/managed IT terms.

## Source Artifacts

- docs/services/professional_services_catalog_v22.md
- docs/governance/local_ai_workstation_build_class_workload_assumptions_review_v1.md
- docs/engagement/local_ai_workstation_blAIne_build_class_workload_assumptions_v1.md
- docs/governance/local_ai_workstation_workload_assumption_claim_boundary_v1.md
- docs/governance/local_ai_workstation_role_fit_build_class_profiles_review_v1.md
- docs/governance/local_ai_workstation_role_fit_build_class_profiles_record_v1.md
- docs/engagement/local_ai_workstation_blAIne_role_fit_build_class_profiles_v1.md
- docs/governance/local_ai_workstation_role_fit_claim_boundary_v1.md

## Formal Build Classes

- micro blAIne: single RTX 3090
- mini blAIne: dual RTX 3090
- prime blAIne: single RTX 4090
- pro blAIne: dual RTX 4090
- core blAIne: single RTX 5090
- blAIne: dual RTX 5090

## Role-Fit Map

- micro blAIne: focused backend / LoRA / RAG / support node
- mini blAIne: main inference / multi-model local AI workstation
- prime blAIne: premium single-GPU developer workstation
- pro blAIne: high-performance dual-GPU AI workstation
- core blAIne: high-end single-GPU command workstation
- blAIne: flagship orchestration / infrastructure node

## Architecture Requirement Boundary

These are architecture requirements only.

These requirements are planning requirements derived from workload assumptions.

These requirements do not select exact parts.

These requirements do not create parts manifests.

These requirements are not benchmark claims.

These requirements are not guaranteed capability claims.

These requirements are not guaranteed model support claims.

These requirements are not production suitability claims.

These requirements are not client outcome claims.

These requirements are not public proof claims.

These requirements are not testimonials or case studies.

These requirements are not sales offers.

These requirements are not delivery authorization.

These requirements are not paid-use authorization.

These requirements are not pricing authorization.

These requirements are not procurement authorization.

These requirements are not hardware purchasing authorization.

These requirements are not hardware sales authorization.

These requirements are not installation authorization.

These requirements are not setup authorization.

These requirements are not warranty or repair responsibility.

These requirements are not production deployment approval.

## Shared Architecture Principles

GPU layout requirements describe the intended accelerator layout for each build class. They do not guarantee model fit, throughput, latency, context length, fine-tuning feasibility, multi-GPU scaling, or combined VRAM.

CPU/platform requirements describe platform posture and coordination needs. They do not select a CPU, socket, chipset, motherboard, cooler, or vendor.

Motherboard and PCIe requirements describe lane, slot, spacing, I/O, and expansion posture. They do not select a motherboard or guarantee compatibility with any GPU, riser, chassis, or add-in card.

RAM requirements describe planning floors and recommended posture. They do not select memory kits, speeds, timings, vendors, validated compatibility lists, or final capacities.

Storage requirements describe NVMe and storage architecture posture. They do not select exact drives, drive counts, vendors, capacities, RAID layouts, filesystems, backup tools, or endurance ratings.

PSU requirements describe capacity class, connector, headroom, transient, and safety posture. They do not select a power supply, cable, connector implementation, circuit, UPS, or electrical installation.

Cooling, airflow, case, noise, power, and thermal requirements describe validation needs. They do not guarantee temperatures, acoustics, sustained-load behavior, office suitability, desk suitability, rack suitability, or room suitability.

Linux, container, and local-AI runtime assumptions describe likely software posture for later validation. They do not authorize software setup, remote administration, managed IT, production deployment, or support commitments.

## Class: micro blAIne

Build class:

single RTX 3090

Role-fit identity:

focused backend / LoRA / RAG / support node

### GPU layout expectations

micro blAIne requires a single-GPU architecture centered on one RTX 3090-class GPU.

The architecture should preserve physical clearance, airflow, power delivery, and serviceability around one 24 GB VRAM-class GPU.

### CPU/platform requirements

micro blAIne requires a stable workstation/server-capable platform for one GPU, backend services, data preparation, embeddings, RAG support, and local utility workloads.

The CPU/platform posture should prioritize reliability, I/O stability, memory capacity, and sustained local service operation over flagship CPU positioning.

### Motherboard / PCIe lane requirements

micro blAIne requires at least one full-length GPU slot with adequate electrical bandwidth for a single RTX 3090-class GPU.

The platform should retain enough PCIe and I/O flexibility for NVMe storage, networking, and possible later utility expansion without forcing a dual-GPU layout.

### RAM floor and recommended RAM posture

micro blAIne has a planning RAM floor of 64 GB.

The recommended RAM posture is 128 GB where RAG, vector indexes, dataset preparation, local services, or heavier multitasking are expected.

Final RAM capacity and compatibility require later parts-manifest review.

### NVMe/storage architecture

micro blAIne requires NVMe-oriented storage planning for operating system, model files, RAG indexes, datasets, logs, and scratch work.

The architecture should separate system use from model/data growth where practical, but exact drives, capacity, endurance, filesystem, backup, and volume layout remain later parts-manifest decisions.

### PSU requirements

micro blAIne requires a PSU capacity class suitable for sustained RTX 3090-class single-GPU load with CPU, storage, and transient headroom.

The PSU posture should account for connector safety, cable routing, sustained backend jobs, and future validation, without selecting an exact PSU.

### Cooling / airflow requirements

micro blAIne requires direct GPU airflow, adequate CPU cooling, and chassis airflow suitable for sustained single-GPU backend and RAG workloads.

Cooling architecture must be validated for long-running embedding, indexing, evaluation, and utility-service workloads.

### Case/enclosure constraints

micro blAIne requires an enclosure with adequate GPU length, GPU thickness, airflow clearance, service access, storage mounting, and cable-management space.

The enclosure should support practical utility-node operation without assuming compact, silent, rack-ready, or desk-safe placement.

### Noise/power/thermal limits

micro blAIne requires later definition of acceptable noise, power draw, thermals, room heat, and sustained-load limits.

No acoustic, thermal, power, or placement claim is authorized by this architecture requirement.

### Expansion requirements

micro blAIne should preserve expansion options for storage, networking, and utility-node peripherals where practical.

Expansion is not assumed to include a second GPU unless later reviewed as a different class or architecture.

### Linux/container/local-AI runtime assumptions

micro blAIne assumes a Linux-capable local AI runtime posture with support for GPU drivers, containerized services, RAG services, vector database tooling, embeddings, and local development utilities.

Runtime assumptions require later validation and do not authorize software setup, managed IT, remote administration, or production deployment.

### Validation boundary

micro blAIne requires validation of GPU thermals, CPU thermals, storage behavior, memory posture, driver/runtime compatibility, RAG workload behavior, sustained utility-service operation, noise, power draw, and placement constraints.

Validation method and pass/fail criteria require later build validation boundary review.

### What must not be claimed yet

micro blAIne must not be claimed to support any specific model, model size, quantization, context length, throughput, latency, fine-tuning method, RAG quality level, uptime target, production deployment, warranty, repair, installation, or support outcome.

### What still requires later parts-manifest review

micro blAIne still requires later parts-manifest review for exact GPU, CPU, motherboard, RAM, NVMe drives, PSU, cooler, case, fans, networking, cabling, operating system posture, and validation tooling.

## Class: mini blAIne

Build class:

dual RTX 3090

Role-fit identity:

main inference / multi-model local AI workstation

### GPU layout expectations

mini blAIne requires a dual-GPU architecture centered on two RTX 3090-class GPUs.

The architecture should support physical spacing, slot access, airflow, power delivery, and serviceability for two 24 GB VRAM-class GPUs.

The architecture must not assume that the two GPUs automatically combine into one 48 GB VRAM pool.

### CPU/platform requirements

mini blAIne requires a platform suitable for coordinating two GPUs, local inference, RAG services, development tools, model comparison, and multi-service workstation use.

The CPU/platform posture should prioritize PCIe layout, I/O stability, memory capacity, thermal headroom, and service concurrency.

### Motherboard / PCIe lane requirements

mini blAIne requires two usable full-length GPU slots with enough electrical bandwidth, spacing, and mechanical clearance for dual RTX 3090-class operation.

The motherboard/platform architecture must preserve NVMe, networking, and service I/O needs while supporting dual-GPU placement.

### RAM floor and recommended RAM posture

mini blAIne has a planning RAM floor of 128 GB.

The recommended RAM posture is 256 GB where multi-model workflows, RAG plus inference, concurrent services, dataset work, or heavier development workloads are expected.

Final RAM capacity and compatibility require later parts-manifest review.

### NVMe/storage architecture

mini blAIne requires NVMe-oriented storage planning for operating system, model libraries, datasets, RAG indexes, local service data, logs, experiment outputs, and scratch work.

The architecture should consider separating system, model, dataset, and active-work storage roles, while exact drives and volume design remain later parts-manifest decisions.

### PSU requirements

mini blAIne requires a high-capacity PSU planning posture suitable for sustained dual RTX 3090-class load with CPU, storage, connector, and transient headroom.

The PSU posture should account for cable safety, GPU connector layout, simultaneous GPU load, and circuit validation without selecting an exact PSU.

### Cooling / airflow requirements

mini blAIne requires strong multi-GPU airflow planning, CPU cooling, exhaust capacity, and chassis clearance for sustained dual-GPU operation.

Cooling architecture must be validated under simultaneous GPU and CPU workload conditions.

### Case/enclosure constraints

mini blAIne requires an enclosure that can physically support dual RTX 3090-class GPUs, adequate slot spacing, airflow paths, service access, cable routing, and storage mounting.

The enclosure must not be treated as compact, quiet, office-neutral, or rack-ready without later validation.

### Noise/power/thermal limits

mini blAIne requires later definition of acceptable noise, room heat, sustained power draw, GPU thermals, CPU thermals, and ambient operating constraints.

No acoustic, thermal, power, or placement claim is authorized by this architecture requirement.

### Expansion requirements

mini blAIne should preserve expansion options for storage, networking, and service I/O after accounting for the two-GPU layout.

Expansion options may be constrained by GPU spacing, PCIe lanes, chassis layout, and cooling requirements.

### Linux/container/local-AI runtime assumptions

mini blAIne assumes a Linux-capable local AI runtime posture with support for dual-GPU drivers, containerized local AI services, model-serving runtimes, RAG services, development tooling, and workload separation across GPUs.

Runtime assumptions require later validation and do not authorize software setup, managed IT, remote administration, or production deployment.

### Validation boundary

mini blAIne requires validation of dual-GPU thermals, CPU thermals, PCIe behavior, driver/runtime behavior, workload separation, possible multi-GPU runtime behavior, storage behavior, memory posture, noise, power draw, and placement constraints.

Validation method and pass/fail criteria require later build validation boundary review.

### What must not be claimed yet

mini blAIne must not be claimed to provide combined VRAM, support any specific model, support any specific multi-GPU runtime, meet any throughput or latency target, provide production suitability, include warranty or repair responsibility, or support installation/setup/managed IT outcomes.

### What still requires later parts-manifest review

mini blAIne still requires later parts-manifest review for exact GPUs, CPU, motherboard, RAM, NVMe drives, PSU, cooler, case, fans, networking, cabling, operating system posture, and validation tooling.

## Class: prime blAIne

Build class:

single RTX 4090

Role-fit identity:

premium single-GPU developer workstation

### GPU layout expectations

prime blAIne requires a single-GPU architecture centered on one RTX 4090-class GPU.

The architecture should preserve physical clearance, airflow, connector safety, and serviceability around one 24 GB VRAM-class high-performance GPU.

### CPU/platform requirements

prime blAIne requires a premium workstation-capable platform for AI development, local inference, RAG prototyping, CUDA/PyTorch work, project builds, and local agent workflow development.

The CPU/platform posture should balance developer responsiveness, I/O, memory support, platform stability, and sustained single-GPU operation.

### Motherboard / PCIe lane requirements

prime blAIne requires at least one full-length GPU slot with adequate electrical bandwidth for a single RTX 4090-class GPU.

The platform should preserve NVMe capacity, networking, and development-workstation I/O without adding dual-GPU complexity.

### RAM floor and recommended RAM posture

prime blAIne has a planning RAM floor of 64 GB.

The recommended RAM posture is 128 GB where development tooling, RAG prototyping, local services, dataset work, or heavier multitasking are expected.

Final RAM capacity and compatibility require later parts-manifest review.

### NVMe/storage architecture

prime blAIne requires fast NVMe-oriented storage planning for operating system, development projects, model files, datasets, RAG indexes, logs, experiment outputs, and scratch work.

The architecture should support practical separation of system, project, model, and scratch data where useful, while exact drives and volume design remain later parts-manifest decisions.

### PSU requirements

prime blAIne requires a PSU capacity class suitable for sustained RTX 4090-class single-GPU load with CPU, storage, connector, and transient headroom.

The PSU posture should account for connector safety, cable routing, development workloads, and future validation without selecting an exact PSU.

### Cooling / airflow requirements

prime blAIne requires direct GPU airflow, strong CPU cooling, and chassis airflow suitable for sustained single-GPU development and inference workloads.

Cooling architecture must be validated for long-running local AI development, inference, and RAG prototype workloads.

### Case/enclosure constraints

prime blAIne requires an enclosure with adequate GPU length, GPU thickness, airflow clearance, service access, storage mounting, and cable-management space.

The enclosure should support a premium workstation posture without assuming silent, compact, desk-safe, or office-suitable placement.

### Noise/power/thermal limits

prime blAIne requires later definition of acceptable noise, power draw, thermals, room heat, and sustained-load limits.

No acoustic, thermal, power, or placement claim is authorized by this architecture requirement.

### Expansion requirements

prime blAIne should preserve expansion options for storage, networking, capture or development peripherals, and future workstation I/O where practical.

Expansion is not assumed to include a second GPU unless later reviewed as a different class or architecture.

### Linux/container/local-AI runtime assumptions

prime blAIne assumes a Linux-capable local AI development runtime posture with support for GPU drivers, CUDA/PyTorch tooling, containers, model-serving runtimes, RAG services, and local agent workflow development.

Runtime assumptions require later validation and do not authorize software setup, managed IT, remote administration, or production deployment.

### Validation boundary

prime blAIne requires validation of GPU thermals, CPU thermals, storage behavior, memory posture, driver/runtime compatibility, development tooling, local inference behavior, noise, power draw, and placement constraints.

Validation method and pass/fail criteria require later build validation boundary review.

### What must not be claimed yet

prime blAIne must not be claimed to support any specific model, model size, quantization, context length, throughput, latency, CUDA/PyTorch workload, production deployment, warranty, repair, installation, setup, managed IT, or support outcome.

### What still requires later parts-manifest review

prime blAIne still requires later parts-manifest review for exact GPU, CPU, motherboard, RAM, NVMe drives, PSU, cooler, case, fans, networking, cabling, operating system posture, and validation tooling.

## Class: pro blAIne

Build class:

dual RTX 4090

Role-fit identity:

high-performance dual-GPU AI workstation

### GPU layout expectations

pro blAIne requires a dual-GPU architecture centered on two RTX 4090-class GPUs.

The architecture should support physical spacing, airflow, connector safety, power delivery, and serviceability for two 24 GB VRAM-class high-performance GPUs.

The architecture must not assume that the two GPUs automatically combine into one 48 GB VRAM pool.

### CPU/platform requirements

pro blAIne requires a high-performance platform suitable for coordinating two GPUs, heavy local inference, multi-service AI workstation use, RAG plus inference plus agent services, and demanding development workflows.

The CPU/platform posture should prioritize PCIe layout, I/O stability, memory capacity, thermal headroom, service concurrency, and sustained multi-GPU operation.

### Motherboard / PCIe lane requirements

pro blAIne requires two usable full-length GPU slots with enough electrical bandwidth, spacing, and mechanical clearance for dual RTX 4090-class operation.

The motherboard/platform architecture must preserve NVMe, networking, and service I/O needs while supporting dual-GPU placement and cooling.

### RAM floor and recommended RAM posture

pro blAIne has a planning RAM floor of 128 GB.

The recommended RAM posture is 256 GB where heavy multi-service workflows, RAG plus inference plus agents, dataset work, or parallel experimentation are expected.

Final RAM capacity and compatibility require later parts-manifest review.

### NVMe/storage architecture

pro blAIne requires substantial NVMe-oriented storage planning for operating system, model libraries, datasets, RAG indexes, local service data, logs, experiment outputs, and high-throughput scratch work.

The architecture should consider separating system, model, dataset, service, and scratch storage roles, while exact drives and volume design remain later parts-manifest decisions.

### PSU requirements

pro blAIne requires a very high-capacity PSU planning posture suitable for sustained dual RTX 4090-class load with CPU, storage, connector, transient, and safety headroom.

The PSU posture should account for cable safety, GPU connector layout, simultaneous GPU load, transient behavior, and circuit validation without selecting an exact PSU.

### Cooling / airflow requirements

pro blAIne requires aggressive multi-GPU airflow planning, CPU cooling, exhaust capacity, GPU spacing, and chassis clearance for sustained dual-GPU operation.

Cooling architecture must be validated under simultaneous GPU, CPU, storage, and service workload conditions.

### Case/enclosure constraints

pro blAIne requires an enclosure that can physically support dual RTX 4090-class GPUs, adequate slot spacing, airflow paths, service access, cable routing, storage mounting, and maintenance clearance.

The enclosure must not be treated as compact, quiet, office-neutral, rack-ready, or easy to place without later validation.

### Noise/power/thermal limits

pro blAIne requires later definition of acceptable noise, room heat, sustained power draw, GPU thermals, CPU thermals, connector behavior, and ambient operating constraints.

No acoustic, thermal, power, or placement claim is authorized by this architecture requirement.

### Expansion requirements

pro blAIne should preserve expansion options for storage, networking, high-speed I/O, and service peripherals after accounting for the two-GPU layout.

Expansion options may be materially constrained by GPU spacing, PCIe lanes, chassis layout, PSU capacity, and cooling requirements.

### Linux/container/local-AI runtime assumptions

pro blAIne assumes a Linux-capable local AI runtime posture with support for dual-GPU drivers, containers, model-serving runtimes, RAG services, local agent services, development tooling, monitoring, and workload separation across GPUs.

Runtime assumptions require later validation and do not authorize software setup, managed IT, remote administration, or production deployment.

### Validation boundary

pro blAIne requires validation of dual-GPU thermals, CPU thermals, PCIe behavior, driver/runtime behavior, workload separation, possible multi-GPU runtime behavior, storage behavior, memory posture, noise, power draw, connector behavior, and placement constraints.

Validation method and pass/fail criteria require later build validation boundary review.

### What must not be claimed yet

pro blAIne must not be claimed to provide combined VRAM, support any specific model, support any specific multi-GPU runtime, meet any throughput or latency target, provide production suitability, include warranty or repair responsibility, or support installation/setup/managed IT outcomes.

### What still requires later parts-manifest review

pro blAIne still requires later parts-manifest review for exact GPUs, CPU, motherboard, RAM, NVMe drives, PSU, cooler, case, fans, networking, cabling, operating system posture, and validation tooling.

## Class: core blAIne

Build class:

single RTX 5090

Role-fit identity:

high-end single-GPU command workstation

### GPU layout expectations

core blAIne requires a single-GPU architecture centered on one RTX 5090-class GPU.

The architecture should preserve physical clearance, airflow, connector safety, power delivery, and serviceability around one next-generation high-end GPU.

Final GPU dimensions, power behavior, connector needs, thermals, and VRAM amount require later parts-manifest review.

### CPU/platform requirements

core blAIne requires a high-end workstation-capable platform for command-workstation use, local AI development, local inference, RAG workflows, agent workflow development, project builds, and operator/developer responsiveness.

The CPU/platform posture should balance command responsiveness, I/O, memory support, platform stability, expansion, and sustained high-end single-GPU operation.

### Motherboard / PCIe lane requirements

core blAIne requires at least one full-length GPU slot with adequate electrical bandwidth for an RTX 5090-class GPU.

The platform should preserve NVMe capacity, networking, and command-workstation I/O without adding dual-GPU complexity.

### RAM floor and recommended RAM posture

core blAIne has a planning RAM floor of 128 GB.

The recommended RAM posture is 256 GB where high-end local AI workflows, RAG, agent services, project builds, or heavy multitasking are expected.

Final RAM capacity and compatibility require later parts-manifest review.

### NVMe/storage architecture

core blAIne requires substantial fast NVMe-oriented storage planning for operating system, model libraries, datasets, RAG indexes, project files, experiment outputs, logs, and scratch work.

The architecture should support practical separation of system, model, project, dataset, and working data where useful, while exact drives and volume design remain later parts-manifest decisions.

### PSU requirements

core blAIne requires a PSU capacity class suitable for a next-generation high-end single-GPU load with CPU, storage, connector, transient, and safety headroom.

The PSU posture must remain provisional until exact RTX 5090-class power behavior and connector requirements are reviewed.

### Cooling / airflow requirements

core blAIne requires strong single-GPU airflow planning, CPU cooling, exhaust capacity, and chassis clearance for sustained high-end local AI workloads.

Cooling architecture must be validated after exact GPU dimensions, cooler design, and power behavior are known.

### Case/enclosure constraints

core blAIne requires an enclosure with adequate GPU length, GPU thickness, airflow clearance, service access, storage mounting, and cable-management space for a next-generation high-end GPU.

The enclosure should support a high-end command-workstation posture without assuming silent, compact, desk-safe, office-suitable, or rack-ready placement.

### Noise/power/thermal limits

core blAIne requires later definition of acceptable noise, power draw, thermals, room heat, and sustained-load limits after exact GPU and cooling architecture are reviewed.

No acoustic, thermal, power, or placement claim is authorized by this architecture requirement.

### Expansion requirements

core blAIne should preserve expansion options for storage, networking, high-speed I/O, command-workstation peripherals, and future local AI workflow needs where practical.

Expansion is not assumed to include a second GPU unless later reviewed as a different class or architecture.

### Linux/container/local-AI runtime assumptions

core blAIne assumes a Linux-capable high-end local AI runtime posture with support for GPU drivers, CUDA/PyTorch tooling, containers, model-serving runtimes, RAG services, local agent workflows, and command-workstation tooling.

Runtime assumptions require later validation and do not authorize software setup, managed IT, remote administration, or production deployment.

### Validation boundary

core blAIne requires validation of GPU thermals, CPU thermals, storage behavior, memory posture, driver/runtime compatibility, command-workstation workflows, local inference behavior, noise, power draw, connector behavior, and placement constraints.

Validation method and pass/fail criteria require later build validation boundary review.

### What must not be claimed yet

core blAIne must not be claimed to support any specific model, model size, quantization, context length, throughput, latency, next-generation GPU behavior, production deployment, warranty, repair, installation, setup, managed IT, or support outcome.

### What still requires later parts-manifest review

core blAIne still requires later parts-manifest review for exact GPU, CPU, motherboard, RAM, NVMe drives, PSU, cooler, case, fans, networking, cabling, operating system posture, and validation tooling.

## Class: blAIne

Build class:

dual RTX 5090

Role-fit identity:

flagship orchestration / infrastructure node

### GPU layout expectations

blAIne requires a dual-GPU architecture centered on two RTX 5090-class GPUs.

The architecture should support physical spacing, airflow, connector safety, power delivery, serviceability, and maintenance access for two next-generation high-end GPUs.

The architecture must not assume that the two GPUs automatically combine into one VRAM pool.

Final GPU dimensions, power behavior, connector needs, thermals, and VRAM amount require later parts-manifest review.

### CPU/platform requirements

blAIne requires a flagship-class platform suitable for coordinating two next-generation high-end GPUs, local AI service orchestration, RAG plus inference plus agent services, private AI lab workflows, monitoring, development tasks, and ecosystem coordination.

The CPU/platform posture should prioritize PCIe layout, I/O stability, memory capacity, expansion, thermals, service concurrency, and sustained infrastructure-node operation.

### Motherboard / PCIe lane requirements

blAIne requires two usable full-length GPU slots with enough electrical bandwidth, spacing, and mechanical clearance for dual RTX 5090-class operation.

The motherboard/platform architecture must preserve NVMe, networking, monitoring, and service I/O needs while supporting dual-GPU placement and cooling.

### RAM floor and recommended RAM posture

blAIne has a planning RAM floor of 256 GB.

The recommended RAM posture is 256 GB or higher with platform headroom for expansion where orchestration workloads, service concurrency, large datasets, RAG indexes, or private AI lab usage are expected.

Final RAM capacity and compatibility require later parts-manifest review.

### NVMe/storage architecture

blAIne requires the most substantial NVMe-oriented storage architecture in the lineup, including planning for operating system, model libraries, datasets, vector indexes, orchestration data, local service data, logs, experiment outputs, and high-throughput scratch work.

The architecture should consider separating system, model, dataset, service, log, and scratch storage roles, while exact drives and volume design remain later parts-manifest decisions.

### PSU requirements

blAIne requires the highest PSU planning posture in the lineup, suitable for sustained dual RTX 5090-class load with CPU, storage, connector, transient, and safety headroom.

The PSU posture must remain provisional until exact RTX 5090-class power behavior, connector requirements, chassis compatibility, and circuit suitability are reviewed.

### Cooling / airflow requirements

blAIne requires rigorous multi-GPU airflow planning, CPU cooling, exhaust capacity, GPU spacing, chassis clearance, cable routing, and maintenance access for sustained flagship operation.

Cooling architecture must be validated under simultaneous GPU, CPU, storage, service, and orchestration workload conditions.

### Case/enclosure constraints

blAIne requires an enclosure that can physically support dual RTX 5090-class GPUs, adequate slot spacing, airflow paths, service access, cable routing, storage mounting, and maintenance clearance.

The enclosure must not be treated as compact, quiet, desk-neutral, office-neutral, rack-ready, or easy to place without later validation.

### Noise/power/thermal limits

blAIne requires later definition of acceptable noise, room heat, sustained power draw, GPU thermals, CPU thermals, connector behavior, circuit requirements, and ambient operating constraints.

No acoustic, thermal, power, circuit, or placement claim is authorized by this architecture requirement.

### Expansion requirements

blAIne should preserve expansion options for storage, networking, monitoring, high-speed I/O, service peripherals, and ecosystem-node connectivity after accounting for the two-GPU layout.

Expansion options may be materially constrained by GPU spacing, PCIe lanes, chassis layout, PSU capacity, cooling requirements, and circuit constraints.

### Linux/container/local-AI runtime assumptions

blAIne assumes a Linux-capable local AI infrastructure runtime posture with support for dual-GPU drivers, containers, model-serving runtimes, RAG services, local agent services, orchestration services, monitoring, and workload separation across GPUs.

Runtime assumptions require later validation and do not authorize software setup, managed IT, remote administration, or production deployment.

### Validation boundary

blAIne requires validation of dual-GPU thermals, CPU thermals, PCIe behavior, driver/runtime behavior, workload separation, possible multi-GPU runtime behavior, storage behavior, memory posture, orchestration service behavior, noise, power draw, connector behavior, room heat, and placement constraints.

Validation method and pass/fail criteria require later build validation boundary review.

### What must not be claimed yet

blAIne must not be claimed to provide combined VRAM, support any specific model, support any specific multi-GPU runtime, meet any throughput or latency target, provide enterprise or production suitability, include warranty or repair responsibility, or support installation/setup/managed IT outcomes.

### What still requires later parts-manifest review

blAIne still requires later parts-manifest review for exact GPUs, CPU, motherboard, RAM, NVMe drives, PSU, cooler, case, fans, networking, cabling, operating system posture, monitoring posture, and validation tooling.

## Build Offering Authorization State

The Local AI Workstation Build Offering remains a separate candidate track.

The Local AI Workstation Build Offering is not yet authorized.

The Local AI Workstation Build Offering is not public-ready.

The Local AI Workstation Build Offering is not publication-active.

The Local AI Workstation Build Offering is not inquiry-active.

The Local AI Workstation Build Offering is not delivery-authorized.

The Local AI Workstation Build Offering is not paid-use authorized.

The Local AI Workstation Build Offering is not pricing-authorized.

The Local AI Workstation Build Offering is not procurement-authorized.

The Local AI Workstation Build Offering is not hardware-purchasing-authorized.

The Local AI Workstation Build Offering is not hardware-sales-authorized.

The Local AI Workstation Build Offering is not installation-authorized.

The Local AI Workstation Build Offering is not setup-authorized.

The Local AI Workstation Build Offering is not software-setup-authorized.

The Local AI Workstation Build Offering is not remote-administration-authorized.

The Local AI Workstation Build Offering is not managed-IT-authorized.

The Local AI Workstation Build Offering is not warranty-authorized.

The Local AI Workstation Build Offering is not repair-authorized.

The Local AI Workstation Build Offering is not production-deployment-authorized.

## Non-Authorization

This artifact does not authorize the Build Offering.

This artifact does not select exact parts.

This artifact does not create parts manifests.

This artifact does not create pricing.

This artifact does not create sales copy.

This artifact does not create purchase language.

This artifact does not create quote language.

This artifact does not create proposal language.

This artifact does not create contract language.

This artifact does not create warranty language.

This artifact does not create procurement terms.

This artifact does not authorize procurement.

This artifact does not authorize hardware purchasing.

This artifact does not authorize hardware sales.

This artifact does not authorize installation.

This artifact does not authorize software setup.

This artifact does not authorize remote administration.

This artifact does not authorize managed IT.

This artifact does not authorize delivery.

This artifact does not authorize paid use.

This artifact does not authorize pricing.

This artifact does not authorize warranty responsibility.

This artifact does not authorize repair responsibility.

This artifact does not authorize production deployment approval.

## Next Required Work

The next coherent steps after hardware architecture requirements are:

- parts manifests
- build validation boundary
- Build Offering composition model
- Build Offering public-readiness review
- later separate authorization for paid use, pricing, quoting, and delivery if those paths are considered
