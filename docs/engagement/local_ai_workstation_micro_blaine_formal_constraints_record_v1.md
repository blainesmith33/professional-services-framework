# Local AI Workstation micro blAIne Formal Constraints Record v1

## 1. Purpose

This record establishes the Phase 0 formal constraints for the standard micro blAIne class before Phase 1 candidate conclusions are made.

It records governed constraints, open variables, prohibited assumptions, research questions, validation requirements, and candidate-only boundaries for the formal standard micro blAIne architecture.

## 2. Status

Internal formal-constraints artifact.

Phase 0 constraint record.

No final parts are selected. No final specification is created. No final bill of materials, purchase list, pricing, procurement, hardware sale, Build Offering activation, installation, setup, support, warranty, guarantee, or production deployment is authorized.

## 3. Governing sources

This constraints record is grounded in:

- docs/governance/local_ai_workstation_codex_prompt_contract_v1.md
- docs/engagement/local_ai_workstation_blAIne_candidate_parts_selection_rubric_v1.md
- docs/governance/local_ai_workstation_candidate_parts_selection_rubric_review_v1.md
- docs/governance/local_ai_workstation_candidate_parts_selection_rubric_claim_boundary_v1.md
- docs/engagement/local_ai_workstation_micro_blaine_candidate_manifest_research_protocol_v1.md
- docs/governance/local_ai_workstation_micro_blaine_candidate_manifest_scope_review_v1.md
- docs/governance/local_ai_workstation_micro_blaine_candidate_manifest_scope_claim_boundary_v1.md
- docs/engagement/local_ai_workstation_blAIne_six_build_standard_architecture_requirements_v1.md
- docs/engagement/local_ai_workstation_blAIne_single_gpu_path_requirement_depth_v1.md
- docs/engagement/local_ai_workstation_blAIne_parts_requirement_matrix_v1.md
- docs/engagement/local_ai_workstation_blAIne_standard_parts_philosophy_v1.md
- docs/engagement/local_ai_workstation_owner_prototype_disposition_path_v1.md
- docs/engagement/local_ai_workstation_micro_blaine_completion_requirements_v1.md
- candidate-parts manifest authorization artifacts
- candidate-parts manifest structure artifacts
- current Local AI Workstation Planning Review boundary artifacts

## 4. Formal class identity

The formal class identity is:

- micro blAIne
- single RTX 3090
- focused backend / LoRA / RAG / support node
- formal single-GPU blAIne class
- Linux-first
- Windows-compatible as a separately evaluated path
- GPU-first
- role-fit
- bounded-configurable
- not a generic custom PC
- not an unrestricted custom build
- not the bottom of a good / better / best ladder

## 5. Fixed constraints

The fixed constraints are:

- one RTX 3090 GPU-class anchor
- no dual-GPU requirement
- no requirement to use a dual-GPU platform
- platform must support the intended RTX 3090 implementation physically and electrically
- platform must support sustained local-AI workstation workloads
- Linux-first compatibility is mandatory
- serviceability is required
- supporting architecture must be selected around the formal role
- owner inventory does not control the standard architecture
- final part approval is not available in this phase
- pricing and procurement are outside scope

## 6. Requirement-derived constraints

CPU capability: stable single-GPU workstation/server-capable CPU posture is required for backend services, embeddings, indexing, data preparation, RAG, local utilities, bounded LoRA-related work, and service concurrency. Exact CPU tier is an OPEN CONSTRAINT.

Memory capacity and stability: 64 GB is the governed planning floor and 128 GB is the recommended posture where heavier RAG, indexes, datasets, local services, or multitasking justify it. Exact capacity, kit composition, speed, timings, topology, QVL status, and stability are RESEARCH-DEPENDENT CONSTRAINTS and VALIDATION-DEPENDENT CONSTRAINTS.

PCIe support: one usable primary full-length GPU slot with appropriate electrical behavior is required. Exact platform PCIe generation, lane sharing, bifurcation, and remaining expansion behavior are RESEARCH-DEPENDENT CONSTRAINTS.

Storage expansion: NVMe-oriented system, model, RAG, dataset, log, cache, and scratch roles are required as categories. Exact device count, capacities, endurance, topology, cooling, lane sharing, backup, and filesystem posture are OPEN CONSTRAINTS for later phases.

Sustained power: sustained single RTX 3090-class capacity with CPU, storage, connector, transient, safety, and service headroom is required. Final PSU wattage is a RESEARCH-DEPENDENT CONSTRAINT and must not be set solely by a generic calculator or GPU recommendation.

Thermals: direct GPU intake, stable CPU cooling, balanced exhaust, VRM/storage airflow, filters, acoustic posture, and sustained-service behavior are required. Exact cooler, fan, airflow, and acoustic thresholds are RESEARCH-DEPENDENT CONSTRAINTS and VALIDATION-DEPENDENT CONSTRAINTS.

Enclosure clearance: the enclosure must support the exact future RTX 3090 implementation, CPU cooler, PSU, storage, cables, airflow, support hardware, and service access. Exact chassis is not established by Phase 0.

Networking: reliable local-service networking is required. Higher-speed networking is optional and workload-dependent. Exact integrated or add-in networking remains an OPEN CONSTRAINT.

Linux runtime: Linux-first device visibility, driver posture, GPU visibility, storage visibility, network visibility, monitoring, local AI runtime, and container-oriented operation require later evidence and validation.

Firmware: BIOS/UEFI maturity, CPU support, memory training, security updates, fan control, monitoring, and device behavior must be reviewed against exact platform candidates. Exact BIOS versions and settings are RESEARCH-DEPENDENT CONSTRAINTS.

Serviceability: assembly, inspection, replacement, cable access, filters, storage access, GPU support, and maintenance must be practical. Exact service procedures are VALIDATION-DEPENDENT CONSTRAINTS.

Validation: configuration review, bench validation, thermal validation, load/stability validation, Linux validation, storage/network validation, restart/recovery review, and workload sanity remain required later. Validation requirements do not mean validation has occurred.

## 7. Open bounded-configuration variables

The open bounded-configuration variables are:

- final CPU tier
- final platform generation
- final motherboard form factor
- final memory capacity
- final storage capacities and topology
- optional high-speed networking
- enclosure size within role-fit boundaries
- cooling and acoustic emphasis
- placement constraints
- Windows-compatible modifier needs
- workload-specific media modifiers
- validation depth
- specific RTX 3090 implementation

These variables must not be resolved without evidence.

## 8. Prohibited assumptions

The following assumptions are prohibited:

- newest means best
- highest core count means best
- gaming leadership means workstation-role suitability
- two GPU slots are required for a single-GPU class
- consumer popularity proves reliability
- ownership proves suitability
- documentation compatibility equals validation
- Linux support can be inferred from Windows support
- Windows behavior can be inferred from Linux behavior
- a large PSU wattage number alone proves suitability
- case GPU-length support alone proves thermal viability
- component-level fit proves whole-build coherence
- current availability authorizes purchasing

## 9. Workload envelope

The workload envelope includes:

- focused backend services
- LoRA-oriented work
- RAG workloads
- support-node functions
- local model serving
- container-oriented operation where governed by later runtime work
- sustained workstation behavior
- model, dataset, cache, and workspace storage needs
- monitoring and recoverability needs

This record does not claim guaranteed model compatibility, guaranteed token throughput, guaranteed training capacity, guaranteed inference performance, or guaranteed production readiness.

## 10. Runtime posture

Linux-first is the default runtime posture.

Windows-compatible is a separately evaluated client-preference path.

OS/runtime posture does not create separate Windows and Linux product classes.

Windows compatibility is not identical runtime behavior.

Linux-first research must evaluate device visibility, driver posture, firmware, GPU visibility, storage behavior, networking behavior, monitoring, containers, local AI runtime requirements, and restart/recovery behavior.

## 11. Physical and placement posture

Phase 1 and later phases must evaluate:

- RTX 3090 length
- height
- thickness
- slot occupation
- support requirements
- connector clearance
- cable bend space
- intake clearance
- exhaust behavior
- CPU-cooler clearance
- PSU clearance
- storage placement
- service access
- realistic workstation placement

Phase 0 does not establish an exact chassis.

## 12. Electrical and power posture

Phase 1 and later phases must evaluate:

- GPU board power
- transient behavior
- CPU sustained power
- combined system load
- connector type
- connector count
- independent cable runs
- cable safety
- PSU protection features
- efficiency
- acoustic behavior
- sustained-load headroom
- physical PSU dimensions

Final PSU wattage must not be set solely from a generic calculator or GPU recommendation.

## 13. Thermal and acoustic posture

The thermal and acoustic posture must account for sustained GPU heat, sustained CPU heat, memory and storage heat, VRM airflow, direct GPU intake, recirculation risk, exhaust capacity, fan quality and control, filters, room and placement conditions, quiet-enough operation for the intended placement, and maintenance access.

Exact thermal and acoustic targets are RESEARCH-DEPENDENT CONSTRAINTS and VALIDATION-DEPENDENT CONSTRAINTS.

## 14. Platform and expansion posture

Phase 1 and later phases must evaluate:

- CPU socket and platform lifecycle
- motherboard firmware maturity
- one usable primary GPU slot
- GPU slot clearance
- M.2 population
- lane sharing
- storage expansion
- network expansion
- optional high-speed networking
- USB and external I/O
- Linux device support
- future bounded configurability

Dual-GPU platform overhead is not required without a role-fit reason.

## 15. Memory posture

Memory remains open for later phases.

The committed posture is:

- 64 GB planning floor
- 128 GB recommended where RAG, indexes, datasets, local services, LoRA/backend tasks, or heavier multitasking justify it

Exact capacity, module count, speed, timings, ECC posture, motherboard QVL status, future expansion, and stability validation remain unresolved.

## 16. Storage posture

Storage remains open for later phases.

The required storage categories include:

- boot/runtime storage
- model storage
- RAG/vector/index storage
- dataset storage
- project/workspace storage
- cache/scratch storage
- service/log storage
- growth and recovery posture

Exact devices, capacities, counts, interfaces, endurance, thermals, filesystems, backup, and lane-sharing effects remain unresolved.

## 17. Networking posture

Networking remains open for later phases.

Reliable local-service networking is required.

Optional high-speed networking may be justified by NAS, model/data movement, dataset movement, RAG/index transfer, media modifiers, collaboration, monitoring, or client-specific workflow needs.

WiFi is a convenience path, not an infrastructure assumption.

Remote administration is not authorized.

## 18. Serviceability posture

The system must remain practical to assemble, inspect, maintain, and service.

Serviceability review must account for GPU insertion and removal, GPU support hardware, power-cable access, motherboard slot access, M.2 access, storage access, fan and filter access, PSU cable access, CPU cooler access, diagnostic visibility, and realistic replacement paths.

## 19. Validation posture

Later work must require:

- configuration review
- bench validation
- thermal validation
- load/stability validation
- Linux validation
- RTX 3090 sustained-load review
- combined CPU/GPU load review
- memory stability validation
- storage thermal review
- networking review
- restart and recovery review
- role-specific workload validation

Validation requirements do not mean validation has occurred.

## 20. Owner-owned inventory separation

The owner-owned partial micro blAIne inventory remains separate from the formal standard micro blAIne architecture.

Ownership does not create candidate preference.

Owner-owned components may be evaluated only through the same requirement, evidence, compatibility, status, and validation analysis applied to any other candidate.

The formal standard research path must not be constrained to reproduce owner-owned inventory.

## 21. Phase 1 research questions

The Phase 1 candidate-research file must answer:

- Which CPU/platform candidates best fit the role without unnecessary platform overhead?
- Which motherboards satisfy the platform, expansion, firmware, serviceability, and Linux-first needs?
- Which chassis candidates can physically and thermally support representative RTX 3090 implementations?
- Which PSU candidates provide defensible sustained-load, transient, connector, safety, acoustic, and lifecycle posture?
- What RTX 3090 dimensional, connector, thermal, firmware, and used-component risks must constrain the supporting architecture?
- Which facts remain UNKNOWN until later component selection or direct validation?
- Which candidates fail mandatory gates?
- Which candidates require later validation before advancement?

## 22. Constraint-change rule

Any change to the formal class identity, GPU anchor, role fit, runtime posture, standard architecture boundary, owner-inventory separation, candidate-only boundary, non-commercial boundary, or final-approval boundary requires a separate explicit governance artifact.

Phase 1 research may identify conflicts, gaps, or validation needs, but it must not silently change Phase 0 constraints.

## 23. Non-authorization boundary

This constraints record is not a final specification, final parts manifest, final bill of materials, purchase list, pricing artifact, procurement plan, hardware sales artifact, or Build Offering activation.

It does not approve final parts, recommend purchasing, recommend retailers, create pricing, authorize procurement, authorize hardware purchasing, authorize hardware sales, authorize delivery, authorize installation, authorize setup, authorize software setup, authorize driver setup, authorize remote administration, authorize managed IT, authorize support, create warranty or repair responsibility, guarantee performance, guarantee model compatibility, or authorize production deployment.

No sale is authorized.
