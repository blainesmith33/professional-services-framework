# Local AI Workstation blAIne Candidate Parts-Manifest Structure v1

Status: Internal GPU-first candidate parts-manifest structure artifact.

Current governing catalog: docs/services/professional_services_catalog_v22.md

Current remote checkpoint: a03342bcc84c86528ed159c98163fc98f3d10a01

## Purpose

This artifact defines the GPU-first candidate parts-manifest structure for the formal blAIne local AI workstation build classes.

This artifact defines future manifest fields and blank category-only scaffolds.

This artifact does not select exact parts.

This artifact does not create final parts manifests.

This artifact does not create bills of materials.

This artifact does not create purchase lists.

This artifact does not create pricing, purchase language, quote language, proposal language, contract language, warranty language, procurement terms, or installation/setup/managed IT terms.

This artifact does not authorize the Local AI Workstation Build Offering.

## Source Artifacts

- docs/services/professional_services_catalog_v22.md
- docs/governance/local_ai_workstation_build_class_workload_assumptions_review_v1.md
- docs/engagement/local_ai_workstation_blAIne_build_class_workload_assumptions_v1.md
- docs/governance/local_ai_workstation_workload_assumption_claim_boundary_v1.md
- docs/governance/local_ai_workstation_hardware_architecture_requirements_review_v1.md
- docs/engagement/local_ai_workstation_blAIne_hardware_architecture_requirements_v1.md
- docs/governance/local_ai_workstation_hardware_architecture_claim_boundary_v1.md

## GPU-First Design Principle

Every formal blAIne build class is GPU-first.

The GPU class is the primary architectural anchor for each build.

CPU, motherboard/platform, PCIe layout, RAM posture, storage architecture, PSU, cooling, enclosure, runtime assumptions, validation needs, and expansion posture must be derived from the GPU class and intended workload role.

The GPU must not be treated as just another line item in a generic PC build.

The candidate manifest structure must preserve GPU-first design logic across all six classes.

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

## Required GPU-First Manifest Fields

Future candidate parts manifests must use these fields in this order:

1. build class name
2. role-fit identity
3. GPU-first design anchor
4. GPU category
5. intended workload posture
6. GPU-driven architecture implications
7. CPU category
8. motherboard/platform category
9. PCIe layout requirements
10. RAM category
11. storage category
12. PSU category
13. cooling category
14. case/enclosure category
15. networking category
16. cabling/accessory category
17. operating system/runtime posture, including Linux-first default, Windows-compatible validation path, and any later dual-runtime boundary where applicable
18. validation notes
19. substitute/acceptable alternative handling
20. unavailable/retired parts handling
21. supply-risk notes
22. compatibility-risk notes
23. thermal/power-risk notes
24. noise/space-risk notes
25. client-responsibility notes
26. owner-responsibility boundary
27. procurement boundary
28. pricing boundary
29. warranty/repair boundary
30. delivery/setup boundary
31. claim boundary

## Field Rules

The GPU-first design anchor and GPU category must appear before supporting platform categories.

Supporting categories must be derived from the GPU class and role-fit workload.

CPU category must be derived from GPU coordination, workload posture, PCIe needs, memory needs, and runtime assumptions.

Motherboard/platform category must be derived from GPU layout, PCIe spacing, PCIe lane needs, RAM posture, storage posture, networking posture, and expansion needs.

RAM category must be derived from workload assumptions, runtime assumptions, and system-memory posture.

Storage category must be derived from model, dataset, RAG, service, log, scratch, and operating-system storage roles.

PSU category must be derived from GPU class, CPU/platform class, storage, connector posture, transient headroom, sustained-load posture, and validation needs.

Cooling and enclosure categories must be derived from GPU count, GPU class, airflow needs, serviceability, power posture, physical clearance, and noise/space constraints.

Operating system/runtime posture must remain a validation and configuration dimension, not a separate product-class split.

Linux-first posture is the default assumption for serious local AI, container-native workflows, server-style workflows, multi-GPU workflows, orchestration workflows, and infrastructure-node workflows.

Windows-compatible posture is valid as a client-preference path for desktop, creator, GUI-heavy, hybrid, or Windows-dependent workflows.

Windows compatibility requires separate validation and must not imply identical runtime behavior to Linux-first posture.

Runtime posture must not authorize software setup, driver setup, remote administration, managed IT, support obligations, warranty or repair responsibility, or production deployment.

Substitute and unavailable-parts handling must preserve the GPU-first design anchor and role-fit workload logic.

## Candidate Manifest Structure Boundary

These are candidate parts-manifest structures only.

These structures are not exact parts selections.

These structures are not bills of materials.

These structures are not purchase lists.

These structures are not procurement terms.

These structures are not pricing.

These structures are not sales offers.

These structures are not benchmark claims.

These structures are not guaranteed capability claims.

These structures are not guaranteed model support claims.

These structures are not production suitability claims.

These structures are not client outcome claims.

These structures are not delivery authorization.

These structures are not paid-use authorization.

These structures are not procurement authorization.

These structures are not hardware purchasing authorization.

These structures are not hardware sales authorization.

These structures are not installation authorization.

These structures are not setup authorization.

These structures are not managed IT authorization.

These structures are not warranty or repair responsibility.

These structures are not production deployment approval.

## Blank GPU-First Manifest Scaffold: micro blAIne

build class name:

micro blAIne

role-fit identity:

focused backend / LoRA / RAG / support node

GPU-first design anchor:

single RTX 3090 class as the architectural anchor for focused utility-node workloads.

GPU category:

single 24 GB VRAM-class GPU category; exact part deferred.

intended workload posture:

focused backend, LoRA, RAG, embeddings, evaluation, dataset, and support-node posture.

GPU-driven architecture implications:

single-GPU airflow, power, memory, storage, and runtime posture must support sustained utility workloads without dual-GPU assumptions.

CPU category:

single-GPU support-node CPU category; exact CPU deferred.

motherboard/platform category:

single-GPU workstation/platform category with enough I/O for storage, networking, and service utilities; exact platform deferred.

PCIe layout requirements:

one usable full-length GPU slot plus storage and networking expansion posture; exact lane map deferred.

RAM category:

support-node RAM posture derived from RAG, dataset, utility service, and local AI runtime assumptions; exact kit deferred.

storage category:

NVMe-oriented system, model, dataset, RAG index, log, and scratch storage categories; exact drives deferred.

PSU category:

single RTX 3090-class sustained-load PSU category with connector and transient headroom; exact PSU deferred.

cooling category:

single-GPU sustained-airflow and CPU-cooling category; exact cooler and fans deferred.

case/enclosure category:

single-GPU utility-node enclosure category with clearance, airflow, service access, and storage space; exact case deferred.

networking category:

local utility-node networking category for RAG, service, and data movement needs; exact networking part deferred.

cabling/accessory category:

power, data, airflow, and service-access accessory category; exact cables and accessories deferred.

operating system/runtime posture, including Linux-first default, Windows-compatible validation path, and any later dual-runtime boundary where applicable:

Linux-first runtime posture is the default for utility services, RAG, embeddings, local development validation, and container-native workflows.

Windows-compatible runtime posture is a client-preference validation path for desktop, creator, GUI-heavy, hybrid, or Windows-dependent workflows.

This does not create separate Windows and Linux product classes.

Windows compatibility requires separate validation and must not be represented as identical runtime behavior to Linux-first posture.

This creates no software setup, driver setup, managed IT, support obligation, warranty/repair responsibility, or production deployment authorization.

validation notes:

validate thermals, sustained utility workloads, storage behavior, runtime compatibility, power draw, noise, and placement.

substitute/acceptable alternative handling:

alternatives must preserve the single RTX 3090-class anchor, role-fit workload, architecture posture, and validation boundary.

unavailable/retired parts handling:

if a candidate part becomes unavailable or retired, replacement must preserve the GPU-first anchor and class architecture before selection.

supply-risk notes:

document availability risk without selecting sources, sellers, prices, or purchase paths.

compatibility-risk notes:

document GPU clearance, power connector, platform, RAM, storage, runtime, and driver compatibility risks before selection.

thermal/power-risk notes:

document sustained single-GPU heat, connector, PSU, circuit, and airflow risks before selection.

noise/space-risk notes:

document placement, acoustic, airflow clearance, and service-access risks before selection.

client-responsibility notes:

record future client-side environment, power, space, network, data, and use-case responsibility questions without authorizing delivery.

owner-responsibility boundary:

owner responsibility is not created by this scaffold; later review must define any responsibility boundary.

procurement boundary:

no procurement, hardware purchasing, purchase list, or seller selection is authorized.

pricing boundary:

no pricing, rates, quotes, estimates, or cost claims are created.

warranty/repair boundary:

no warranty, repair, replacement, support, or service responsibility is created.

delivery/setup boundary:

no delivery, installation, setup, software setup, remote administration, managed IT, or production deployment is authorized.

claim boundary:

no benchmark, guaranteed capability, guaranteed model support, production suitability, client outcome, public proof, or sales claim is created.

## Blank GPU-First Manifest Scaffold: mini blAIne

build class name:

mini blAIne

role-fit identity:

main inference / multi-model local AI workstation

GPU-first design anchor:

dual RTX 3090 class as the architectural anchor for main local inference and multi-model workstation workloads.

GPU category:

dual 24 GB VRAM-class GPU category; exact parts deferred.

intended workload posture:

main local inference, multi-model workflow, RAG plus inference, local assistant runtime, development, and model-comparison posture.

GPU-driven architecture implications:

dual-GPU spacing, airflow, PCIe, power, runtime, and workload-separation posture must drive supporting categories; combined VRAM must not be assumed.

CPU category:

dual-GPU coordination CPU category; exact CPU deferred.

motherboard/platform category:

dual-GPU workstation/platform category with physical spacing, I/O, RAM, storage, and networking support; exact platform deferred.

PCIe layout requirements:

two usable full-length GPU slots plus storage and networking expansion posture; exact lane map deferred.

RAM category:

multi-model workstation RAM posture derived from dual-GPU, RAG, service, and development workload assumptions; exact kit deferred.

storage category:

NVMe-oriented system, model-library, dataset, RAG index, service data, log, and scratch storage categories; exact drives deferred.

PSU category:

dual RTX 3090-class sustained-load PSU category with connector and transient headroom; exact PSU deferred.

cooling category:

dual-GPU airflow, CPU-cooling, exhaust, and spacing category; exact coolers and fans deferred.

case/enclosure category:

dual-GPU enclosure category with clearance, airflow path, service access, cable routing, and storage space; exact case deferred.

networking category:

local workstation networking category for model, RAG, service, and data movement needs; exact networking part deferred.

cabling/accessory category:

dual-GPU power, data, airflow, service-access, and cable-management accessory category; exact cables and accessories deferred.

operating system/runtime posture, including Linux-first default, Windows-compatible validation path, and any later dual-runtime boundary where applicable:

Linux-first runtime posture is the default for dual-GPU drivers, workload separation, model-serving, RAG, serious local AI, container-native workflows, and multi-GPU validation.

Windows-compatible runtime posture is a client-preference validation path for desktop, creator, GUI-heavy, hybrid, or Windows-dependent workflows.

This does not create separate Windows and Linux product classes.

Windows compatibility requires separate validation and must not be represented as identical runtime behavior to Linux-first posture.

This creates no software setup, driver setup, managed IT, support obligation, warranty/repair responsibility, or production deployment authorization.

validation notes:

validate dual-GPU thermals, PCIe behavior, workload separation, runtime compatibility, storage behavior, power draw, noise, and placement.

substitute/acceptable alternative handling:

alternatives must preserve the dual RTX 3090-class anchor, role-fit workload, architecture posture, and validation boundary.

unavailable/retired parts handling:

if a candidate part becomes unavailable or retired, replacement must preserve the dual-GPU anchor and class architecture before selection.

supply-risk notes:

document availability risk without selecting sources, sellers, prices, or purchase paths.

compatibility-risk notes:

document GPU spacing, power connector, platform, RAM, storage, runtime, driver, and chassis compatibility risks before selection.

thermal/power-risk notes:

document sustained dual-GPU heat, connector, PSU, circuit, and airflow risks before selection.

noise/space-risk notes:

document larger chassis, acoustic, airflow clearance, and service-access risks before selection.

client-responsibility notes:

record future client-side environment, power, space, network, data, and use-case responsibility questions without authorizing delivery.

owner-responsibility boundary:

owner responsibility is not created by this scaffold; later review must define any responsibility boundary.

procurement boundary:

no procurement, hardware purchasing, purchase list, or seller selection is authorized.

pricing boundary:

no pricing, rates, quotes, estimates, or cost claims are created.

warranty/repair boundary:

no warranty, repair, replacement, support, or service responsibility is created.

delivery/setup boundary:

no delivery, installation, setup, software setup, remote administration, managed IT, or production deployment is authorized.

claim boundary:

no benchmark, guaranteed capability, guaranteed model support, production suitability, client outcome, public proof, or sales claim is created.

## Blank GPU-First Manifest Scaffold: prime blAIne

build class name:

prime blAIne

role-fit identity:

premium single-GPU developer workstation

GPU-first design anchor:

single RTX 4090 class as the architectural anchor for premium single-GPU developer workstation workloads.

GPU category:

single 24 GB VRAM-class high-performance GPU category; exact part deferred.

intended workload posture:

premium local AI development, local inference, RAG prototyping, development tooling, and lower-complexity single-GPU workstation posture.

GPU-driven architecture implications:

single high-performance GPU airflow, power, connector, runtime, storage, and developer-workstation posture must drive supporting categories.

CPU category:

premium single-GPU developer CPU category; exact CPU deferred.

motherboard/platform category:

single-GPU developer workstation platform category with high I/O, NVMe, memory, and expansion posture; exact platform deferred.

PCIe layout requirements:

one usable full-length GPU slot plus storage, networking, and workstation expansion posture; exact lane map deferred.

RAM category:

premium single-GPU developer RAM posture derived from development, RAG, local service, and multitasking assumptions; exact kit deferred.

storage category:

NVMe-oriented system, project, model, dataset, RAG index, log, experiment, and scratch storage categories; exact drives deferred.

PSU category:

single RTX 4090-class sustained-load PSU category with connector and transient headroom; exact PSU deferred.

cooling category:

single high-performance GPU airflow and CPU-cooling category; exact cooler and fans deferred.

case/enclosure category:

premium single-GPU workstation enclosure category with clearance, airflow, service access, and storage space; exact case deferred.

networking category:

developer workstation networking category for local AI development, RAG, data movement, and service testing; exact networking part deferred.

cabling/accessory category:

power, data, airflow, service-access, and workstation accessory category; exact cables and accessories deferred.

operating system/runtime posture, including Linux-first default, Windows-compatible validation path, and any later dual-runtime boundary where applicable:

Linux-first runtime posture is the default for GPU drivers, development tools, model-serving, RAG, local agent workflow validation, serious local AI, and container-native workflows.

Windows-compatible runtime posture is a client-preference validation path for desktop, creator, GUI-heavy, hybrid, or Windows-dependent workflows.

This does not create separate Windows and Linux product classes.

Windows compatibility requires separate validation and must not be represented as identical runtime behavior to Linux-first posture.

This creates no software setup, driver setup, managed IT, support obligation, warranty/repair responsibility, or production deployment authorization.

validation notes:

validate single-GPU thermals, connector behavior, development workflow behavior, runtime compatibility, storage behavior, power draw, noise, and placement.

substitute/acceptable alternative handling:

alternatives must preserve the single RTX 4090-class anchor, role-fit workload, architecture posture, and validation boundary.

unavailable/retired parts handling:

if a candidate part becomes unavailable or retired, replacement must preserve the GPU-first anchor and class architecture before selection.

supply-risk notes:

document availability risk without selecting sources, sellers, prices, or purchase paths.

compatibility-risk notes:

document GPU clearance, power connector, platform, RAM, storage, runtime, driver, and chassis compatibility risks before selection.

thermal/power-risk notes:

document sustained single-GPU heat, connector, PSU, circuit, and airflow risks before selection.

noise/space-risk notes:

document workstation placement, acoustic, airflow clearance, and service-access risks before selection.

client-responsibility notes:

record future client-side environment, power, space, network, data, and use-case responsibility questions without authorizing delivery.

owner-responsibility boundary:

owner responsibility is not created by this scaffold; later review must define any responsibility boundary.

procurement boundary:

no procurement, hardware purchasing, purchase list, or seller selection is authorized.

pricing boundary:

no pricing, rates, quotes, estimates, or cost claims are created.

warranty/repair boundary:

no warranty, repair, replacement, support, or service responsibility is created.

delivery/setup boundary:

no delivery, installation, setup, software setup, remote administration, managed IT, or production deployment is authorized.

claim boundary:

no benchmark, guaranteed capability, guaranteed model support, production suitability, client outcome, public proof, or sales claim is created.

## Blank GPU-First Manifest Scaffold: pro blAIne

build class name:

pro blAIne

role-fit identity:

high-performance dual-GPU AI workstation

GPU-first design anchor:

dual RTX 4090 class as the architectural anchor for high-performance dual-GPU AI workstation workloads.

GPU category:

dual 24 GB VRAM-class high-performance GPU category; exact parts deferred.

intended workload posture:

heavy local inference, multi-service workstation, RAG plus inference plus agent services, parallel experimentation, and high-performance development posture.

GPU-driven architecture implications:

dual high-performance GPU spacing, airflow, connector safety, PCIe, power, runtime, and workload-separation posture must drive supporting categories; combined VRAM must not be assumed.

CPU category:

high-performance dual-GPU coordination CPU category; exact CPU deferred.

motherboard/platform category:

dual-GPU high-performance workstation platform category with physical spacing, I/O, RAM, storage, networking, and cooling support; exact platform deferred.

PCIe layout requirements:

two usable full-length GPU slots plus storage, networking, and high-speed I/O expansion posture; exact lane map deferred.

RAM category:

high-performance dual-GPU workstation RAM posture derived from multi-service, RAG, agent, dataset, and parallel workload assumptions; exact kit deferred.

storage category:

NVMe-oriented system, model-library, dataset, RAG index, service data, log, experiment, and high-throughput scratch storage categories; exact drives deferred.

PSU category:

dual RTX 4090-class high-capacity PSU category with connector, transient, and sustained-load headroom; exact PSU deferred.

cooling category:

aggressive dual-GPU airflow, CPU-cooling, exhaust, spacing, and sustained-load cooling category; exact coolers and fans deferred.

case/enclosure category:

dual high-performance GPU enclosure category with clearance, airflow path, service access, cable routing, storage mounting, and maintenance space; exact case deferred.

networking category:

high-performance workstation networking category for local service stacks, RAG, data movement, and development workflows; exact networking part deferred.

cabling/accessory category:

dual high-performance GPU power, data, airflow, service-access, and cable-management accessory category; exact cables and accessories deferred.

operating system/runtime posture, including Linux-first default, Windows-compatible validation path, and any later dual-runtime boundary where applicable:

Linux-first runtime posture is the default for dual-GPU drivers, workload separation, model-serving, RAG, agent services, monitoring, serious local AI, container-native workflows, and multi-GPU validation.

Windows-compatible runtime posture is a client-preference validation path for desktop, creator, GUI-heavy, hybrid, or Windows-dependent workflows.

This does not create separate Windows and Linux product classes.

Windows compatibility requires separate validation and must not be represented as identical runtime behavior to Linux-first posture.

This creates no software setup, driver setup, managed IT, support obligation, warranty/repair responsibility, or production deployment authorization.

validation notes:

validate dual-GPU thermals, connector behavior, PCIe behavior, workload separation, runtime compatibility, storage behavior, power draw, noise, and placement.

substitute/acceptable alternative handling:

alternatives must preserve the dual RTX 4090-class anchor, role-fit workload, architecture posture, and validation boundary.

unavailable/retired parts handling:

if a candidate part becomes unavailable or retired, replacement must preserve the dual-GPU anchor and class architecture before selection.

supply-risk notes:

document availability risk without selecting sources, sellers, prices, or purchase paths.

compatibility-risk notes:

document GPU spacing, connector, platform, RAM, storage, runtime, driver, chassis, and cooling compatibility risks before selection.

thermal/power-risk notes:

document sustained dual-GPU heat, connector, PSU, circuit, transient, and airflow risks before selection.

noise/space-risk notes:

document large chassis, acoustic, airflow clearance, room heat, and service-access risks before selection.

client-responsibility notes:

record future client-side environment, power, space, network, data, and use-case responsibility questions without authorizing delivery.

owner-responsibility boundary:

owner responsibility is not created by this scaffold; later review must define any responsibility boundary.

procurement boundary:

no procurement, hardware purchasing, purchase list, or seller selection is authorized.

pricing boundary:

no pricing, rates, quotes, estimates, or cost claims are created.

warranty/repair boundary:

no warranty, repair, replacement, support, or service responsibility is created.

delivery/setup boundary:

no delivery, installation, setup, software setup, remote administration, managed IT, or production deployment is authorized.

claim boundary:

no benchmark, guaranteed capability, guaranteed model support, production suitability, client outcome, public proof, or sales claim is created.

## Blank GPU-First Manifest Scaffold: core blAIne

build class name:

core blAIne

role-fit identity:

high-end single-GPU command workstation

GPU-first design anchor:

single RTX 5090 class as the architectural anchor for high-end single-GPU command workstation workloads.

GPU category:

single next-generation high-end GPU category; exact part deferred.

intended workload posture:

high-end command workstation, local AI development, local inference, RAG workflows, agent workflow development, and premium single-user operation posture.

GPU-driven architecture implications:

single next-generation GPU clearance, airflow, connector, power, runtime, storage, and command-workstation posture must drive supporting categories.

CPU category:

high-end single-GPU command workstation CPU category; exact CPU deferred.

motherboard/platform category:

high-end single-GPU workstation platform category with memory, NVMe, networking, expansion, and sustained-load posture; exact platform deferred.

PCIe layout requirements:

one usable full-length GPU slot plus storage, networking, command-workstation I/O, and expansion posture; exact lane map deferred.

RAM category:

high-end command workstation RAM posture derived from local AI, RAG, agent, project, and multitasking assumptions; exact kit deferred.

storage category:

NVMe-oriented system, model-library, project, dataset, RAG index, log, experiment, and scratch storage categories; exact drives deferred.

PSU category:

single RTX 5090-class high-capacity PSU category with connector, transient, and sustained-load headroom; exact PSU deferred.

cooling category:

strong single next-generation GPU airflow, CPU-cooling, exhaust, and sustained-load cooling category; exact cooler and fans deferred.

case/enclosure category:

high-end single-GPU command workstation enclosure category with clearance, airflow, service access, storage space, and cable-management posture; exact case deferred.

networking category:

command workstation networking category for local AI workflows, RAG, data movement, and service testing; exact networking part deferred.

cabling/accessory category:

next-generation GPU power, data, airflow, service-access, and workstation accessory category; exact cables and accessories deferred.

operating system/runtime posture, including Linux-first default, Windows-compatible validation path, and any later dual-runtime boundary where applicable:

Linux-first runtime posture is the default for high-end GPU drivers, development tools, model-serving, RAG, local agent workflows, command-workstation validation, serious local AI, and container-native workflows.

Windows-compatible runtime posture is a client-preference validation path for desktop, creator, GUI-heavy, hybrid, or Windows-dependent workflows.

This does not create separate Windows and Linux product classes.

Windows compatibility requires separate validation and must not be represented as identical runtime behavior to Linux-first posture.

This creates no software setup, driver setup, managed IT, support obligation, warranty/repair responsibility, or production deployment authorization.

validation notes:

validate next-generation GPU thermals, connector behavior, command-workstation workflows, runtime compatibility, storage behavior, power draw, noise, and placement.

substitute/acceptable alternative handling:

alternatives must preserve the single RTX 5090-class anchor, role-fit workload, architecture posture, and validation boundary.

unavailable/retired parts handling:

if a candidate part becomes unavailable or retired, replacement must preserve the GPU-first anchor and class architecture before selection.

supply-risk notes:

document availability risk without selecting sources, sellers, prices, or purchase paths.

compatibility-risk notes:

document GPU clearance, connector, platform, RAM, storage, runtime, driver, chassis, and cooling compatibility risks before selection.

thermal/power-risk notes:

document sustained single high-end GPU heat, connector, PSU, circuit, transient, and airflow risks before selection.

noise/space-risk notes:

document command-workstation placement, acoustic, airflow clearance, room heat, and service-access risks before selection.

client-responsibility notes:

record future client-side environment, power, space, network, data, and use-case responsibility questions without authorizing delivery.

owner-responsibility boundary:

owner responsibility is not created by this scaffold; later review must define any responsibility boundary.

procurement boundary:

no procurement, hardware purchasing, purchase list, or seller selection is authorized.

pricing boundary:

no pricing, rates, quotes, estimates, or cost claims are created.

warranty/repair boundary:

no warranty, repair, replacement, support, or service responsibility is created.

delivery/setup boundary:

no delivery, installation, setup, software setup, remote administration, managed IT, or production deployment is authorized.

claim boundary:

no benchmark, guaranteed capability, guaranteed model support, production suitability, client outcome, public proof, or sales claim is created.

## Blank GPU-First Manifest Scaffold: blAIne

build class name:

blAIne

role-fit identity:

flagship orchestration / infrastructure node

GPU-first design anchor:

dual RTX 5090 class as the architectural anchor for flagship orchestration and infrastructure-node workloads.

GPU category:

dual next-generation high-end GPU category; exact parts deferred.

intended workload posture:

flagship local AI orchestration, local AI services, RAG plus inference plus agent services, private AI lab workflows, and ecosystem coordination posture.

GPU-driven architecture implications:

dual next-generation GPU spacing, airflow, connector safety, PCIe, power, runtime, orchestration, and workload-separation posture must drive supporting categories; combined VRAM must not be assumed.

CPU category:

flagship dual-GPU orchestration CPU category; exact CPU deferred.

motherboard/platform category:

flagship dual-GPU infrastructure platform category with physical spacing, I/O, memory, storage, networking, monitoring, and cooling support; exact platform deferred.

PCIe layout requirements:

two usable full-length GPU slots plus storage, networking, monitoring, service I/O, and expansion posture; exact lane map deferred.

RAM category:

flagship orchestration RAM posture derived from multi-service, RAG, agent, dataset, service concurrency, and private lab assumptions; exact kit deferred.

storage category:

NVMe-oriented system, model-library, dataset, vector index, service data, orchestration data, log, experiment, and high-throughput scratch storage categories; exact drives deferred.

PSU category:

dual RTX 5090-class highest-capacity PSU category with connector, transient, sustained-load, circuit, and safety headroom; exact PSU deferred.

cooling category:

rigorous dual next-generation GPU airflow, CPU-cooling, exhaust, spacing, serviceability, and sustained orchestration-load cooling category; exact coolers and fans deferred.

case/enclosure category:

flagship dual-GPU enclosure category with clearance, airflow path, service access, cable routing, storage mounting, maintenance space, and placement constraints; exact case deferred.

networking category:

flagship orchestration networking category for local services, RAG, data movement, monitoring, and ecosystem-node connectivity; exact networking part deferred.

cabling/accessory category:

dual next-generation GPU power, data, airflow, service-access, monitoring, and cable-management accessory category; exact cables and accessories deferred.

operating system/runtime posture, including Linux-first default, Windows-compatible validation path, and any later dual-runtime boundary where applicable:

Linux-first runtime posture is the default for dual-GPU drivers, containers, model-serving, RAG, agent services, orchestration services, monitoring, workload separation validation, serious local AI, server-style workflows, multi-GPU workflows, orchestration workflows, and infrastructure-node workflows.

Windows-compatible runtime posture is a client-preference validation path for desktop, creator, GUI-heavy, hybrid, or Windows-dependent workflows.

This does not create separate Windows and Linux product classes.

Windows compatibility requires separate validation and must not be represented as identical runtime behavior to Linux-first posture.

This creates no software setup, driver setup, managed IT, support obligation, warranty/repair responsibility, or production deployment authorization.

validation notes:

validate dual-GPU thermals, connector behavior, PCIe behavior, workload separation, runtime compatibility, service behavior, storage behavior, power draw, room heat, noise, and placement.

substitute/acceptable alternative handling:

alternatives must preserve the dual RTX 5090-class anchor, role-fit workload, architecture posture, and validation boundary.

unavailable/retired parts handling:

if a candidate part becomes unavailable or retired, replacement must preserve the dual-GPU anchor and class architecture before selection.

supply-risk notes:

document availability risk without selecting sources, sellers, prices, or purchase paths.

compatibility-risk notes:

document GPU spacing, connector, platform, RAM, storage, runtime, driver, chassis, cooling, and monitoring compatibility risks before selection.

thermal/power-risk notes:

document sustained dual high-end GPU heat, connector, PSU, circuit, transient, room heat, and airflow risks before selection.

noise/space-risk notes:

document largest-class placement, acoustic, airflow clearance, room heat, service-access, and maintenance risks before selection.

client-responsibility notes:

record future client-side environment, power, space, network, data, and use-case responsibility questions without authorizing delivery.

owner-responsibility boundary:

owner responsibility is not created by this scaffold; later review must define any responsibility boundary.

procurement boundary:

no procurement, hardware purchasing, purchase list, or seller selection is authorized.

pricing boundary:

no pricing, rates, quotes, estimates, or cost claims are created.

warranty/repair boundary:

no warranty, repair, replacement, support, or service responsibility is created.

delivery/setup boundary:

no delivery, installation, setup, software setup, remote administration, managed IT, or production deployment is authorized.

claim boundary:

no benchmark, guaranteed capability, guaranteed model support, production suitability, client outcome, public proof, or sales claim is created.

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

This artifact does not create final parts manifests.

This artifact does not select exact parts.

This artifact does not create bills of materials.

This artifact does not create purchase lists.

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

This artifact does not authorize delivery.

This artifact does not authorize installation.

This artifact does not authorize setup.

This artifact does not authorize software setup.

This artifact does not authorize remote administration.

This artifact does not authorize managed IT.

This artifact does not authorize paid use.

This artifact does not authorize pricing.

This artifact does not authorize warranty responsibility.

This artifact does not authorize repair responsibility.

This artifact does not authorize production deployment approval.

## Next Required Work

The next coherent steps after GPU-first candidate parts-manifest structure are:

- candidate class parts manifests, if exact parts selection is later reviewed
- build validation boundary
- Build Offering composition model
- Build Offering public-readiness review
- later separate authorization for paid use, pricing, quoting, and delivery if those paths are considered
