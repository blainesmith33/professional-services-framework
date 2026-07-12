# Local AI Workstation micro blAIne Platform-Critical Candidate Research v1

## 1. Purpose

This artifact records Phase 1 platform-critical candidate research for the formal standard micro blAIne class.

It names actual candidates only for CPU/platform, motherboard/platform, chassis/enclosure, and PSU, and it researches RTX 3090 implementation constraints that shape the supporting architecture.

It preserves source traceability, uncertainty, validation requirements, category-level candidate boundaries, whole-build non-completion, owner-inventory separation, and non-commercial boundaries.

## 2. Status

Internal candidate-only research artifact.

Phase 1 platform-critical architecture research.

No final part is selected. No whole-build candidate configuration is approved. No final bill of materials, purchase list, pricing, retailer recommendation, procurement, hardware sale, Build Offering activation, installation, setup, support, warranty, guarantee, or production deployment is authorized.

Rubric-integrity refinement note: this version normalizes mandatory gate states and replaces compressed scoring strings with criterion-level scoring tables. Evidence-driven score reductions are rubric-alignment refinements, not final approval decisions.

## 3. Research date

Research date: 2026-07-12.

Access date for external sources: 2026-07-12 unless otherwise stated in the source register.

## 4. Governing artifacts

This research is governed by:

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

## 5. Formal micro blAIne definition

- class: micro blAIne
- GPU anchor: one RTX 3090
- role fit: focused backend / LoRA / RAG / support node
- architecture path: formal single-GPU blAIne class
- runtime posture: Linux-first by default
- Windows-compatible posture: separately evaluated client-preference path
- design posture: GPU-first, role-fit, bounded-configurable
- product relationship: formal blAIne design, not a generic custom PC
- hierarchy relationship: not an entry-level product and not the bottom of a good / better / best ladder

## 6. Research method

Research used current external evidence. Primary technical sources were preferred. Exact product models were verified from manufacturer specifications, official support pages, manuals, BIOS records, CPU support lists, chassis specifications, PSU specifications, and NVIDIA RTX 3090 technical documentation where available.

Candidate facts are traceable to source IDs in the source register. Documented compatibility is distinguished from direct validation. Manufacturer claims are distinguished from independent testing. Uncertainty remains explicit. Candidate selection rubric v1 governs the evaluation. micro blAIne research protocol v1 governs sequencing and evidence. No price or retailer ranking was considered. No purchasing decision was made.

This refinement did not add Tier 2 evidence merely to preserve high scores. Where existing evidence did not meet the rubric's raw-score-5 definition, scores were lowered and validation requirements were preserved.

## 7. Source hierarchy used

Tier 1 sources used include AMD official processor specifications, ASUS official motherboard specifications and support pages, ASRock Rack official motherboard specifications, NVIDIA official RTX 3090 specifications, ASUS ROG official RTX 3090 implementation specifications, Fractal Design official case specifications and manuals/download listings, Corsair official case specifications and quick-start documentation listing, Seasonic official PSU specifications and documentation listing, be quiet! official PSU specifications, and Linux kernel official driver documentation where reviewed.

Tier 2 sources were not added in this refinement. No Tier 2 source is used as the sole basis for a PASS result or HIGH confidence rating.

Tier 3 sources, retailer listings, marketplace listings, search-result snippets, and AI-generated summaries were not used as authoritative technical evidence.

## 8. Evidence-confidence method

Evidence confidence follows the committed rubric: HIGH, MODERATE, LOW, or UNKNOWN.

For this Phase 1 artifact, no direct controlled validation was performed. Documentation-supported candidates generally do not receive HIGH confidence for behavioral suitability.

## 9. Candidate-status method

Allowed statuses in this batch are ELIGIBLE CANDIDATE, ALTERNATE CANDIDATE, CONDITIONAL CANDIDATE, RESEARCH GAP, REJECTED, and VALIDATION REQUIRED.

Candidate status is category-level and provisional. No status is final approval. No whole-build PREFERRED CANDIDATE status is assigned.

Candidates with applicable UNKNOWN mandatory gates use CONDITIONAL CANDIDATE, RESEARCH GAP, or VALIDATION REQUIRED as the controlling unresolved status. ALTERNATE CANDIDATE may appear only as a comparative descriptor when the unresolved status remains explicit.

## 10. Phase 0 constraints summary

Phase 0 constraints are sufficiently established for Phase 1 research.

The fixed class identity is one RTX 3090, single-GPU, Linux-first, focused backend / LoRA / RAG / support node, GPU-first, role-fit, bounded-configurable, formal blAIne architecture.

Open constraints remain visible for final CPU tier, platform generation, motherboard form factor, exact RTX 3090 implementation, final memory, storage topology, optional high-speed networking, cooling, acoustics, placement, Windows-compatible modifier needs, workload-specific media modifiers, and validation depth.

## 11. RTX 3090 implementation envelope

The GPU class is fixed as one RTX 3090. No replacement GPU class is introduced.

Representative implementation facts:

- NVIDIA RTX 3090 Founders Edition is documented by NVIDIA with 24 GB GDDR6X, PCIe Gen 4 support, 313 mm length, 138 mm width, 3-slot thickness, 350 W graphics card power, 750 W required system power in NVIDIA's reference system assumption, and a supplementary-power path using 2x PCIe 8-pin cables to an included 12-pin adapter. Source: S-RTX-01.
- NVIDIA states that graphics card specifications vary by add-in-card manufacturer and that actual shipping specifications must be checked with the add-in-card manufacturer. Source: S-RTX-01.
- ASUS ROG Strix GeForce RTX 3090 OC Edition 24GB, model ROG-STRIX-RTX3090-O24G-GAMING, was reviewed as a representative partner implementation with approximately 318.5 mm length, 140.1 mm height, 57.8 mm thickness, 2.9-slot posture, and 3x 8-pin auxiliary power connectors according to ASUS's official specification page. Source: S-RTX-02.

Implementation constraints: reviewed length range is at least 313 mm to approximately 318.5 mm and is not exhaustive; reviewed height range is at least 138 mm to approximately 140.1 mm before connector and cable bend space; reviewed thickness range is approximately 2.9 slots to 3 slots; power-connector patterns include NVIDIA FE two-8-pin-to-12-pin adapter and ASUS partner 3x 8-pin; exact board power, cooling design, support needs, VBIOS, board revision, thermal-pad condition, fan wear, used-component provenance, warranty-transfer status, thermal behavior, memory temperature, and chassis airflow remain open.

No RTX 3090 implementation is finally selected.

Gate key: G1 GPU-class compatibility; G2 form-factor and physical-fit compatibility; G3 required PCIe generation, slot, lane, and bifurcation compatibility; G4 dual-GPU spacing and topology compatibility where applicable; G5 electrical compatibility; G6 PSU capacity and connector compatibility; G7 thermal and airflow viability; G8 memory compatibility and capacity posture; G9 storage and expansion compatibility; G10 Linux-first compatibility; G11 required Windows-compatible path feasibility where applicable; G12 workload-role suitability; G13 serviceability and assembly feasibility; G14 safety and standards acceptability; G15 evidence sufficiency; G16 no known class-identity conflict; G17 no known dependency on unsupported assumptions.

Score key: raw scores are 0-5. Weighted points equal criterion weight x raw score / 5. Raw score and weighted points are different values.

## 12. CPU/platform candidate research

Rubric version: docs/engagement/local_ai_workstation_blAIne_candidate_parts_selection_rubric_v1.md.

### CPU-01 - AMD Ryzen 9 7900

Candidate identifier: CPU-01. Manufacturer: AMD. Exact model: AMD Ryzen 9 7900. Hardware revision: Raphael AM5; exact stepping not selected. Component category: CPU/platform. Applicable micro blAIne role: focused backend / LoRA / RAG / support node.

Key official specifications: 12 cores, 24 threads, AM5 socket, 65 W default TDP, DDR5, PCIe 5.0, 28 total / 24 usable native PCIe lanes, ECC support requiring motherboard support, Ubuntu and RHEL listed by AMD as OS support. Sources: S-CPU-01.

Mandatory-gate results: G1 PASS; G2 PASS with cooler and chassis still open; G3 PASS; G4 NOT APPLICABLE; G5 PASS; G6 NOT APPLICABLE; G7 PASS at documentation level with direct thermal validation still required; G8 PASS; G9 PASS; G10 PASS at AMD OS-support documentation level with full device validation still required; G11 PASS for feasible separately evaluated Windows-compatible path; G12 PASS; G13 PASS at documentation level; G14 PASS at documentation level; G15 PASS; G16 PASS; G17 PASS.

Mandatory-gate rationale: The CPU preserves the single-RTX-3090 class identity, avoids unnecessary dual-GPU platform overhead, and has sufficient documented core/thread posture for the role. Conditionality is recorded in unresolved questions and validation requirements, not in gate values.

| Criterion | Weight | Raw score | Weighted points | Criterion rationale | Evidence source IDs | Criterion evidence confidence |
| --------- | -----: | --------: | --------------: | ------------------- | ------------------- | ----------------------------- |
| Role-fit and architecture alignment | 20 | 4 | 16.0 | 12C/24T and 65 W default TDP fit the support-node role well; score is not 5 because no direct micro blAIne workload validation exists. | S-CPU-01 | MODERATE |
| Stability and reliability posture | 15 | 4 | 12.0 | AMD documentation supports mainstream AM5 posture; sustained stability depends on motherboard BIOS, memory, cooling, and load validation. | S-CPU-01 | MODERATE |
| Linux-first compatibility | 12 | 4 | 9.6 | AMD lists Ubuntu and RHEL support, but exact device stack and workload runtime are not validated. | S-CPU-01 | MODERATE |
| Thermal and acoustic suitability | 10 | 4 | 8.0 | 65 W default TDP is favorable, but measured thermal/acoustic behavior in the future system is absent. | S-CPU-01 | MODERATE |
| Electrical and power-delivery suitability | 10 | 4 | 8.0 | CPU power posture is manageable at documentation level; board VRM, PSU, and mixed-load behavior remain validation-dependent. | S-CPU-01 | MODERATE |
| Physical integration and serviceability | 8 | 4 | 6.4 | AM5 socket fit is straightforward once board/cooler are chosen; physical serviceability depends on final cooler and chassis. | S-CPU-01 | MODERATE |
| Expansion and bounded-configurability support | 7 | 4 | 5.6 | PCIe 5.0 and usable lane posture support a single-GPU platform; exact expansion depends on motherboard. | S-CPU-01 | MODERATE |
| Validation burden and evidence quality | 6 | 4 | 4.8 | Official documentation is strong enough for candidate research, but direct bench, thermal, Linux, and workload validation remain absent. | S-CPU-01 | MODERATE |
| Lifecycle, firmware, and support posture | 5 | 4 | 4.0 | AM5 support posture is documented; exact BIOS/AGESA behavior is motherboard-dependent. | S-CPU-01 | MODERATE |
| Supply continuity and replacement posture | 4 | 4 | 3.2 | Current AMD product documentation supports replacement-path research; supply is not purchase authorization. | S-CPU-01 | MODERATE |
| Windows-compatible workflow feasibility | 3 | 3 | 1.8 | Windows-compatible path is feasible for the CPU, but Windows behavior is separate from Linux-first behavior and not validated. | S-CPU-01 | MODERATE |

Total weighted score: 79.4 / 100.

Evidence-confidence rating: MODERATE. Validation-status distinction: documentation review completed; direct configuration validation not performed. Candidate status: ELIGIBLE CANDIDATE; VALIDATION REQUIRED.

Source summary: AMD official specification page and OS support statement. Known strengths: 12C/24T, lower default TDP, AM5 continuity, DDR5, PCIe 5.0, Linux OS support statement. Known tradeoffs: not a server CPU; no direct micro blAIne validation. Known conflicts: none decisive. Unresolved questions: motherboard, memory topology, ECC behavior, cooler, BIOS, Linux runtime, sustained CPU/GPU mixed load. Cross-component dependencies: AM5 motherboard support, BIOS/AGESA maturity, DDR5, cooler, chassis airflow, PSU headroom. Required validation: CONFIGURATION REVIEW REQUIRED; BENCH VALIDATION REQUIRED; THERMAL VALIDATION REQUIRED; LOAD/STABILITY VALIDATION REQUIRED; LINUX VALIDATION REQUIRED; WINDOWS-COMPATIBILITY VALIDATION REQUIRED if that modifier is later declared. Research date: 2026-07-12.

Candidate-only boundary statement: Internal candidate research only; not final approval, not a purchase recommendation, no price or purchase authorization, and no Build Offering activation.

### CPU-02 - AMD Ryzen 9 7900X

Candidate identifier: CPU-02. Manufacturer: AMD. Exact model: AMD Ryzen 9 7900X. Hardware revision: Raphael AM5; exact stepping not selected. Component category: CPU/platform. Applicable micro blAIne role: focused backend / LoRA / RAG / support node.

Key official specifications: 12 cores, 24 threads, AM5 socket, 170 W default TDP, DDR5, 28 total / 24 usable native PCIe lanes, ECC support requiring motherboard support, liquid cooler recommended by AMD, Ubuntu and RHEL listed by AMD as OS support. Sources: S-CPU-02.

Mandatory-gate results: G1 PASS; G2 PASS with cooler and chassis still open; G3 PASS; G4 NOT APPLICABLE; G5 PASS; G6 NOT APPLICABLE; G7 PASS at documentation level with higher thermal burden recorded separately; G8 PASS; G9 PASS; G10 PASS at AMD OS-support documentation level with full device validation still required; G11 PASS for feasible separately evaluated Windows-compatible path; G12 PASS; G13 PASS at documentation level; G14 PASS at documentation level; G15 PASS; G16 PASS; G17 PASS.

Mandatory-gate rationale: The CPU is eligible at documentation level, but the 170 W default TDP creates thermal and acoustic conditions that remain visible in tradeoffs and validation requirements.

| Criterion | Weight | Raw score | Weighted points | Criterion rationale | Evidence source IDs | Criterion evidence confidence |
| --------- | -----: | --------: | --------------: | ------------------- | ------------------- | ----------------------------- |
| Role-fit and architecture alignment | 20 | 4 | 16.0 | 12C/24T fits service concurrency, but higher default TDP is less aligned with efficient micro posture than CPU-01. | S-CPU-02 | MODERATE |
| Stability and reliability posture | 15 | 4 | 12.0 | AMD documentation supports the CPU, but sustained stability depends on board, memory, cooler, and validation. | S-CPU-02 | MODERATE |
| Linux-first compatibility | 12 | 4 | 9.6 | AMD lists Ubuntu and RHEL support; exact runtime and platform-device behavior remain unvalidated. | S-CPU-02 | MODERATE |
| Thermal and acoustic suitability | 10 | 3 | 6.0 | 170 W default TDP and AMD liquid-cooler note increase thermal/acoustic burden; no measured micro build data exists. | S-CPU-02 | MODERATE |
| Electrical and power-delivery suitability | 10 | 3 | 6.0 | Higher CPU power draw is acceptable only with suitable board/PSU/cooling; combined-load validation is absent. | S-CPU-02 | MODERATE |
| Physical integration and serviceability | 8 | 3 | 4.8 | AM5 integration is ordinary, but likely stronger cooling complicates service access and chassis planning. | S-CPU-02 | MODERATE |
| Expansion and bounded-configurability support | 7 | 4 | 5.6 | Native PCIe and AM5 posture support a single-GPU platform; exact expansion depends on motherboard. | S-CPU-02 | MODERATE |
| Validation burden and evidence quality | 6 | 4 | 4.8 | Official CPU documentation is usable, but thermal/load validation burden is higher than CPU-01. | S-CPU-02 | MODERATE |
| Lifecycle, firmware, and support posture | 5 | 4 | 4.0 | AM5 support is documented; exact firmware behavior is board-dependent. | S-CPU-02 | MODERATE |
| Supply continuity and replacement posture | 4 | 4 | 3.2 | AMD product documentation supports replacement-path research; supply notes are not sourcing guidance. | S-CPU-02 | MODERATE |
| Windows-compatible workflow feasibility | 3 | 3 | 1.8 | Feasible CPU-level Windows path, but OS behavior is separate and unvalidated. | S-CPU-02 | MODERATE |

Total weighted score: 73.8 / 100.

Evidence-confidence rating: MODERATE. Validation-status distinction: documentation review completed; direct configuration validation not performed. Candidate status: ALTERNATE CANDIDATE; VALIDATION REQUIRED.

Source summary: AMD official specification page and OS support statement. Known strengths: CPU throughput for data preparation and service concurrency. Known tradeoffs: higher cooling demand and acoustic risk. Known conflicts: no decisive conflict, but role-fit efficiency is weaker than CPU-01. Unresolved questions: workload justification, cooler and airflow selection, sustained mixed-load behavior. Cross-component dependencies: AM5 motherboard, cooler, chassis airflow, PSU headroom, BIOS/AGESA maturity. Required validation: CONFIGURATION REVIEW REQUIRED; BENCH VALIDATION REQUIRED; THERMAL VALIDATION REQUIRED; LOAD/STABILITY VALIDATION REQUIRED; LINUX VALIDATION REQUIRED. Research date: 2026-07-12.

Candidate-only boundary statement: Internal candidate research only; not final approval, not a purchase recommendation, no price or purchase authorization, and no Build Offering activation.

### CPU-03 - AMD Ryzen 7 9700X

Candidate identifier: CPU-03. Manufacturer: AMD. Exact model: AMD Ryzen 7 9700X. Hardware revision: Granite Ridge AM5; exact stepping not selected. Component category: CPU/platform. Applicable micro blAIne role: focused backend / LoRA / RAG / support node.

Key official specifications: 8 cores, 16 threads, AM5 socket, 65 W default TDP, DDR5, PCIe 5.0, 28 total / 24 usable native PCIe lanes, 256 GB max memory listed by AMD, ECC support requiring motherboard support, Ubuntu and RHEL listed by AMD as OS support. Sources: S-CPU-03.

Mandatory-gate results: G1 PASS; G2 PASS; G3 PASS; G4 NOT APPLICABLE; G5 PASS; G6 NOT APPLICABLE; G7 PASS at documentation level with direct thermal validation still required; G8 PASS; G9 PASS; G10 PASS at AMD OS-support documentation level with full device validation still required; G11 PASS for feasible separately evaluated Windows-compatible path; G12 PASS with lower service-concurrency ceiling recorded separately; G13 PASS at documentation level; G14 PASS at documentation level; G15 PASS; G16 PASS; G17 PASS.

Mandatory-gate rationale: The CPU is eligible at documentation level, but fewer cores/threads than the 12-core candidates create a workload-concurrency limitation that remains visible in scoring and validation.

| Criterion | Weight | Raw score | Weighted points | Criterion rationale | Evidence source IDs | Criterion evidence confidence |
| --------- | -----: | --------: | --------------: | ------------------- | ------------------- | ----------------------------- |
| Role-fit and architecture alignment | 20 | 4 | 16.0 | Efficient AM5 CPU fits a bounded support-node path; fewer cores than 12-core options limit heavier concurrency. | S-CPU-03 | MODERATE |
| Stability and reliability posture | 15 | 4 | 12.0 | AMD documentation supports current-generation AM5 posture; stability in exact board/memory remains unvalidated. | S-CPU-03 | MODERATE |
| Linux-first compatibility | 12 | 4 | 9.6 | AMD lists Ubuntu and RHEL support; full platform and workload runtime validation is absent. | S-CPU-03 | MODERATE |
| Thermal and acoustic suitability | 10 | 4 | 8.0 | 65 W default TDP is favorable, but no measured exact-configuration thermal/acoustic evidence exists. | S-CPU-03 | MODERATE |
| Electrical and power-delivery suitability | 10 | 4 | 8.0 | Power posture appears manageable from documentation; board/PSU mixed-load behavior remains validation-dependent. | S-CPU-03 | MODERATE |
| Physical integration and serviceability | 8 | 4 | 6.4 | AM5 integration is straightforward after board/cooler selection; direct assembly validation is absent. | S-CPU-03 | MODERATE |
| Expansion and bounded-configurability support | 7 | 3 | 4.2 | PCIe and memory posture are sufficient, but CPU concurrency headroom is more bounded than 12-core candidates. | S-CPU-03 | MODERATE |
| Validation burden and evidence quality | 6 | 4 | 4.8 | Official specs are adequate for candidate research; workload concurrency and Linux validation remain open. | S-CPU-03 | MODERATE |
| Lifecycle, firmware, and support posture | 5 | 4 | 4.0 | Current AM5 generation is supported in documentation; exact BIOS support is motherboard-dependent. | S-CPU-03 | MODERATE |
| Supply continuity and replacement posture | 4 | 4 | 3.2 | AMD product documentation supports replacement-path research; supply is not purchase authorization. | S-CPU-03 | MODERATE |
| Windows-compatible workflow feasibility | 3 | 3 | 1.8 | CPU-level Windows feasibility is plausible, but Windows behavior remains separate and unvalidated. | S-CPU-03 | MODERATE |

Total weighted score: 78.0 / 100.

Evidence-confidence rating: MODERATE. Validation-status distinction: documentation review completed; direct configuration validation not performed. Candidate status: ALTERNATE CANDIDATE; VALIDATION REQUIRED.

Source summary: AMD official specification page and OS support statement. Known strengths: efficient TDP, current AM5 generation, 256 GB maximum memory statement. Known tradeoffs: fewer cores/threads may constrain concurrent services, indexing, preprocessing, or multitasking. Known conflicts: none decisive. Unresolved questions: service-concurrency fit, BIOS support, memory topology, Linux validation. Cross-component dependencies: AM5 motherboard, BIOS for Ryzen 9000, cooler, memory, chassis airflow. Required validation: CONFIGURATION REVIEW REQUIRED; BENCH VALIDATION REQUIRED; LOAD/STABILITY VALIDATION REQUIRED; LINUX VALIDATION REQUIRED. Research date: 2026-07-12.

Candidate-only boundary statement: Internal candidate research only; not final approval, not a purchase recommendation, no price or purchase authorization, and no Build Offering activation.

## 13. Motherboard/platform candidate research

### MB-01 - ASRock Rack B650D4U-2L2T/BCM

Candidate identifier: MB-01. Manufacturer: ASRock Rack. Exact model: B650D4U-2L2T/BCM. Hardware revision: exact board revision not verified. Component category: motherboard/platform. Applicable micro blAIne role: focused backend / LoRA / RAG / support node.

Key official specifications: microATX 9.6 x 9.6 in, supports AMD EPYC 4005/4004 and Ryzen 9000/8000/7000 processors, 4 DDR5 ECC/non-ECC UDIMM slots, 1 PCIe 5.0 x16, 1 PCIe 5.0 x4, 1 PCIe 4.0 x1, 1 M.2 PCIe 5.0 x4, 4 SATA 6Gb/s, 2 RJ45 10GbE by Broadcom BCM57416, 2 RJ45 1GbE by Intel i210, IPMI remote management, support tabs for manual, CPU support list, memory QVL, HDD QVL, and TPM QVL. Source: S-MB-01.

Mandatory-gate results: G1 PASS; G2 PASS at documentation level with chassis/GPU clearance still open; G3 PASS for one PCIe 5.0 x16 GPU slot; G4 NOT APPLICABLE; G5 PASS; G6 NOT APPLICABLE; G7 UNKNOWN pending chassis/cooler airflow; G8 PASS at documentation level; G9 PASS with storage-topology limitation recorded separately; G10 UNKNOWN pending Linux validation for exact NIC/IPMI/storage behavior; G11 UNKNOWN because Windows-compatible behavior is not established; G12 PASS; G13 PASS at documentation level; G14 PASS at documentation level; G15 PASS; G16 PASS; G17 PASS because unresolved assumptions are visible rather than hidden.

Mandatory-gate rationale: The board is plausible for a service-oriented support node, but thermal, Linux-device, Windows-compatible, revision, and storage-topology conditions require a controlling conditional status.

| Criterion | Weight | Raw score | Weighted points | Criterion rationale | Evidence source IDs | Criterion evidence confidence |
| --------- | -----: | --------: | --------------: | ------------------- | ------------------- | ----------------------------- |
| Role-fit and architecture alignment | 20 | 4 | 16.0 | Service-oriented board features align with support-node use; exact standard fit remains unvalidated. | S-MB-01 | MODERATE |
| Stability and reliability posture | 15 | 4 | 12.0 | ECC-capable posture and server-style features support reliability research; exact revision and QVL remain incomplete. | S-MB-01 | MODERATE |
| Linux-first compatibility | 12 | 3 | 7.2 | Linux evidence for exact NIC/IPMI/storage behavior is incomplete, so score reflects unresolved validation. | S-MB-01, S-LINUX-01 | LOW to MODERATE |
| Thermal and acoustic suitability | 10 | 3 | 6.0 | Motherboard thermal viability depends on chassis, airflow, VRM load, and GPU heat; no direct validation exists. | S-MB-01 | LOW to MODERATE |
| Electrical and power-delivery suitability | 10 | 4 | 8.0 | PCIe x16 and board documentation support electrical fit at candidate level; exact CPU/GPU load behavior unvalidated. | S-MB-01 | MODERATE |
| Physical integration and serviceability | 8 | 4 | 6.4 | microATX and IPMI support service posture; exact chassis/GPU slot access remains open. | S-MB-01 | MODERATE |
| Expansion and bounded-configurability support | 7 | 3 | 4.2 | 10GbE is strong, but one M.2 slot may constrain later storage topology. | S-MB-01 | MODERATE |
| Validation burden and evidence quality | 6 | 3 | 3.6 | Official specs exist, but detailed manual/QVL and direct Linux validation are incomplete. | S-MB-01 | MODERATE |
| Lifecycle, firmware, and support posture | 5 | 4 | 4.0 | ASRock Rack support tabs indicate documentation/support posture; exact BIOS version remains open. | S-MB-01 | MODERATE |
| Supply continuity and replacement posture | 4 | 3 | 2.4 | Server-style exact model may be less broadly replaceable; no sourcing guidance is inferred. | S-MB-01 | LOW to MODERATE |
| Windows-compatible workflow feasibility | 3 | 2 | 1.2 | Windows-compatible path is weakly applicable and not documented here; Linux-first service posture dominates. | S-MB-01 | LOW |

Total weighted score: 71.0 / 100.

Evidence-confidence rating: MODERATE for official specifications; LOW to MODERATE for Linux-first device behavior. Validation-status distinction: documentation review partially completed; exact manual/QVL contents, revision, and direct validation not completed. Candidate status: CONDITIONAL CANDIDATE; VALIDATION REQUIRED.

Source summary: ASRock Rack official product page and support-tab listing. Known strengths: service posture, IPMI, ECC-capable memory support, 10GbE plus 1GbE, one PCIe 5.0 x16 GPU path. Known tradeoffs: fewer M.2 slots; exact QVL contents not captured; Linux behavior needs validation. Known conflicts: no decisive conflict, but storage topology may need add-in or SATA/NAS support. Unresolved questions: board revision, BIOS, CPU support detail, memory QVL, Broadcom 10GbE Linux behavior, IPMI behavior, fan control, M.2 thermal behavior. Cross-component dependencies: CPU, chassis, RTX 3090 slot clearance, memory, storage, networking role, Linux validation. Required validation: DOCUMENTATION REVIEW REQUIRED; CONFIGURATION REVIEW REQUIRED; BENCH VALIDATION REQUIRED; LINUX VALIDATION REQUIRED; STORAGE/NETWORK WORKFLOW VALIDATION REQUIRED; LOAD/STABILITY VALIDATION REQUIRED. Research date: 2026-07-12.

Candidate-only boundary statement: Internal candidate research only; not final approval, not a purchase recommendation, no price or purchase authorization, and no Build Offering activation.

### MB-02 - ASUS ProArt X870E-CREATOR WIFI

Candidate identifier: MB-02. Manufacturer: ASUS. Exact model: ProArt X870E-CREATOR WIFI. Hardware revision: exact retail board revision and Wi-Fi module variant not selected; ASUS notes Wi-Fi module may vary. Component category: motherboard/platform. Applicable micro blAIne role: focused backend / LoRA / RAG / support node with expansion-oriented modifier.

Key official specifications: AM5 socket, AMD X870E chipset, supports Ryzen 9000/8000/7000 desktop processors, 4 DIMM slots up to 256 GB DDR5, ECC and non-ECC unbuffered DIMM support, two PCIe 5.0 x16 slots supporting x16 or x8/x8 and x8/x4/x4 modes, 4 M.2 slots and 4 SATA ports, M.2_2 sharing bandwidth with PCIEX16(G5)_2, Marvell AQtion 10Gb Ethernet, Intel 2.5Gb Ethernet, Wi-Fi 7 module variance, USB4, BIOS FlashBack, official CPU support list, BIOS page, and manual page. Sources: S-MB-02, S-MB-03, S-MB-04, S-MB-05.

Mandatory-gate results: G1 PASS; G2 PASS at documentation level with GPU/cooler/chassis clearance still open; G3 PASS with lane-sharing conditions recorded separately; G4 NOT APPLICABLE; G5 PASS; G6 NOT APPLICABLE; G7 UNKNOWN pending full-load thermal validation; G8 PASS at documentation level; G9 PASS with lane-sharing condition recorded separately; G10 UNKNOWN because ASUS lists Windows 11 as OS support and Linux behavior for Marvell/Intel/Wi-Fi devices requires validation; G11 PASS for Windows-compatible path; G12 PASS; G13 PASS at documentation level; G14 PASS at documentation level; G15 PASS; G16 PASS; G17 PASS because Wi-Fi variance and lane sharing are visible unresolved conditions, not hidden assumptions.

Mandatory-gate rationale: The board has strong expansion posture, but unknown thermal and Linux-first gates make CONDITIONAL CANDIDATE the controlling status; ALTERNATE CANDIDATE is only comparative.

| Criterion | Weight | Raw score | Weighted points | Criterion rationale | Evidence source IDs | Criterion evidence confidence |
| --------- | -----: | --------: | --------------: | ------------------- | ------------------- | ----------------------------- |
| Role-fit and architecture alignment | 20 | 4 | 16.0 | Strong single-GPU platform with expansion headroom; may be more platform than default micro needs. | S-MB-02 | MODERATE |
| Stability and reliability posture | 15 | 4 | 12.0 | BIOS and CPU support documentation are active; exact memory and Linux stability remain unvalidated. | S-MB-03, S-MB-04, S-MB-05 | MODERATE |
| Linux-first compatibility | 12 | 2 | 4.8 | ASUS page lists Windows, and Linux behavior for integrated devices remains UNKNOWN despite related AQtion driver documentation. | S-MB-02, S-LINUX-01 | LOW to MODERATE |
| Thermal and acoustic suitability | 10 | 3 | 6.0 | Board thermal fit depends on GPU, case, airflow, M.2 population, and sensors; no measured exact configuration. | S-MB-02 | LOW to MODERATE |
| Electrical and power-delivery suitability | 10 | 4 | 8.0 | PCIe and AM5 documentation support electrical fit; final load behavior remains unvalidated. | S-MB-02 | MODERATE |
| Physical integration and serviceability | 8 | 4 | 6.4 | ATX layout and service features support assembly; exact slot/cable/GPU clearance remains open. | S-MB-02, S-MB-05 | MODERATE |
| Expansion and bounded-configurability support | 7 | 4 | 5.6 | M.2, USB4, 10GbE, and PCIe posture are strong, but evidence is documentation-only and lane sharing remains. | S-MB-02 | MODERATE |
| Validation burden and evidence quality | 6 | 3 | 3.6 | Primary documentation is good, but Linux device validation and lane-population testing remain substantial. | S-MB-02, S-MB-03, S-MB-04, S-MB-05 | MODERATE |
| Lifecycle, firmware, and support posture | 5 | 4 | 4.0 | BIOS updates and manuals support lifecycle posture; exact future firmware behavior remains open. | S-MB-04, S-MB-05 | MODERATE |
| Supply continuity and replacement posture | 4 | 4 | 3.2 | Current official product/support pages support replacement-path research without sourcing guidance. | S-MB-02 | MODERATE |
| Windows-compatible workflow feasibility | 3 | 3 | 1.8 | Windows-compatible path is plausible because ASUS lists Windows 11, but it is separate from Linux-first validation. | S-MB-02 | MODERATE |

Total weighted score: 71.4 / 100.

Evidence-confidence rating: MODERATE for official specifications and BIOS/CPU support; LOW to MODERATE for Linux-first integrated-device behavior. Validation-status distinction: documentation review completed for specs, BIOS, CPU support, and manuals; direct validation not performed. Candidate status: CONDITIONAL CANDIDATE; ALTERNATE CANDIDATE; VALIDATION REQUIRED.

Source summary: ASUS official specifications, CPU support list, BIOS history, manual listing, and Linux kernel AQtion driver documentation as related evidence. Known strengths: M.2/storage posture, USB4, 10GbE plus 2.5GbE, 256 GB memory capacity, active BIOS support. Known tradeoffs: may exceed default micro role, Windows-only OS statement, Wi-Fi module variance, PCIe/M.2 sharing. Known conflicts: no decisive conflict, but Linux-first gate remains UNKNOWN. Unresolved questions: exact Wi-Fi module, exact 10GbE Linux behavior, M.2 lane plan, memory QVL, BIOS, fan-control behavior under Linux. Cross-component dependencies: AM5 CPU, RTX 3090 slot/case fit, M.2 topology, high-speed networking, memory, Linux validation. Required validation: DOCUMENTATION REVIEW REQUIRED; CONFIGURATION REVIEW REQUIRED; BENCH VALIDATION REQUIRED; LINUX VALIDATION REQUIRED; STORAGE/NETWORK WORKFLOW VALIDATION REQUIRED; LOAD/STABILITY VALIDATION REQUIRED. Research date: 2026-07-12.

Candidate-only boundary statement: Internal candidate research only; not final approval, not a purchase recommendation, no price or purchase authorization, and no Build Offering activation.

### MB-03 - ASUS PRIME X670E-PRO WIFI

Candidate identifier: MB-03. Manufacturer: ASUS. Exact model: PRIME X670E-PRO WIFI. Hardware revision: exact board revision not verified; this model appears in the owner-owned inventory path but ownership is not a selection reason. Component category: motherboard/platform. Applicable micro blAIne role: focused backend / LoRA / RAG / support node.

Key official specifications: AM5 socket, AMD X670 chipset, support for Ryzen 9000/8000/7000 and Ryzen 7000 processors per ASUS page, 4 DIMM slots up to 192 GB DDR5 ECC/non-ECC unbuffered, 1 PCIe 5.0 x16 slot for Ryzen 9000/7000, 4 M.2 slots and 4 SATA ports with M.2_2 sharing bandwidth with SATA6G_1/2, Realtek 2.5Gb Ethernet, Wi-Fi 6E, BIOS FlashBack, BIOS updates into 2026, Windows 11/10 OS listing, and manual listing. Sources: S-MB-06, S-MB-07, S-MB-08.

Mandatory-gate results: G1 PASS; G2 PASS at documentation level with chassis/GPU/cooler clearance still open; G3 PASS for one PCIe 5.0 x16 GPU slot; G4 NOT APPLICABLE; G5 PASS; G6 NOT APPLICABLE; G7 UNKNOWN pending thermal validation; G8 PASS at documentation level; G9 PASS with M.2/SATA lane-sharing limitation recorded separately; G10 UNKNOWN because ASUS OS statement is Windows and Linux device behavior requires validation; G11 PASS for Windows-compatible path; G12 PASS; G13 PASS at documentation level; G14 PASS at documentation level; G15 PASS; G16 PASS; G17 PASS because owner-owned status and lane limitations are visible rather than hidden assumptions.

Mandatory-gate rationale: The board can support a one-GPU AM5 path, but thermal and Linux-first UNKNOWN gates require a controlling conditional status. Ownership creates no preference.

| Criterion | Weight | Raw score | Weighted points | Criterion rationale | Evidence source IDs | Criterion evidence confidence |
| --------- | -----: | --------: | --------------: | ------------------- | ------------------- | ----------------------------- |
| Role-fit and architecture alignment | 20 | 3 | 12.0 | Fits a one-GPU AM5 path, but is less service-oriented than MB-01 and less expansion-rich than MB-02. | S-MB-06 | MODERATE |
| Stability and reliability posture | 15 | 3 | 9.0 | BIOS documentation exists, but exact Linux, memory, and revision stability remain unresolved. | S-MB-07, S-MB-08 | MODERATE |
| Linux-first compatibility | 12 | 2 | 4.8 | ASUS lists Windows OS support; Linux device behavior is not established. | S-MB-06 | LOW |
| Thermal and acoustic suitability | 10 | 3 | 6.0 | Board thermal behavior depends on chassis, GPU, M.2 load, and sensors; no direct validation exists. | S-MB-06 | LOW to MODERATE |
| Electrical and power-delivery suitability | 10 | 3 | 6.0 | PCIe 5.0 x16 supports the GPU path, but final CPU/GPU/load behavior remains unvalidated. | S-MB-06 | MODERATE |
| Physical integration and serviceability | 8 | 4 | 6.4 | ATX layout and BIOS FlashBack support serviceability; exact GPU/cable access remains open. | S-MB-06, S-MB-08 | MODERATE |
| Expansion and bounded-configurability support | 7 | 4 | 5.6 | Four M.2 slots are useful, but M.2/SATA sharing and later network needs remain. | S-MB-06 | MODERATE |
| Validation burden and evidence quality | 6 | 3 | 3.6 | Official specs and BIOS pages exist; Linux and storage-lane validation burden remains meaningful. | S-MB-06, S-MB-07, S-MB-08 | MODERATE |
| Lifecycle, firmware, and support posture | 5 | 4 | 4.0 | BIOS updates into 2026 support firmware posture; future exact version remains open. | S-MB-07 | MODERATE |
| Supply continuity and replacement posture | 4 | 3 | 2.4 | Product/support documentation supports research, but ownership and availability do not establish suitability. | S-MB-06 | MODERATE |
| Windows-compatible workflow feasibility | 3 | 3 | 1.8 | ASUS lists Windows 11/10, but Windows behavior is separate and unvalidated. | S-MB-06 | MODERATE |

Total weighted score: 61.6 / 100.

Evidence-confidence rating: MODERATE for official specifications and BIOS record; LOW to MODERATE for Linux-first behavior. Validation-status distinction: documentation review completed for official specs and BIOS listing; direct validation not performed. Candidate status: CONDITIONAL CANDIDATE; VALIDATION REQUIRED.

Source summary: ASUS official specifications, BIOS page, and manual listing; repository owner-inventory artifacts record the owner-owned context, but ownership creates no preference. Known strengths: one PCIe 5.0 x16 GPU slot, four M.2 slots, BIOS updates into 2026, ATX form factor. Known tradeoffs: Linux-first support not documented by ASUS, Realtek/Wi-Fi behavior requires validation, lane-sharing with M.2/SATA, owner-owned context must remain separate. Known conflicts: no decisive conflict, but no standard-line preference is created by ownership. Unresolved questions: Linux behavior, Wi-Fi behavior, revision, memory QVL, storage topology, BIOS, fan-control behavior. Cross-component dependencies: AM5 CPU, ATX chassis, RTX 3090 clearance, later memory/storage/network decisions, Linux validation. Required validation: DOCUMENTATION REVIEW REQUIRED; CONFIGURATION REVIEW REQUIRED; BENCH VALIDATION REQUIRED; LINUX VALIDATION REQUIRED; STORAGE/NETWORK WORKFLOW VALIDATION REQUIRED; LOAD/STABILITY VALIDATION REQUIRED. Research date: 2026-07-12.

Candidate-only boundary statement: Internal candidate research only; not final approval, not a purchase recommendation, no price or purchase authorization, and no Build Offering activation.

## 14. Chassis/enclosure candidate research

### CH-01 - Fractal Design Meshify 2 Black Solid

Candidate identifier: CH-01. Manufacturer: Fractal Design. Exact model: Meshify 2 Black Solid, SKU FD-C-MES2A-01. Hardware revision: exact production revision not verified. Component category: chassis/enclosure. Applicable micro blAIne role: focused backend / LoRA / RAG / support node.

Key official specifications: E-ATX up to 285 mm, ATX, mATX, Mini-ITX support; ATX PSU; PSU max length 250 mm with HDD cage installed; GPU max length 470 mm open layout or 445 mm with front fan, 290 mm storage layout; CPU cooler max height 185 mm; front/top/bottom radiator support; 30 mm cable routing space; 7+2 expansion slots; top/front/bottom dust filters; 9 total 120/140 mm fan mounts; product sheet and manual listed. Source: S-CH-01.

Mandatory-gate results: G1 PASS; G2 PASS at documentation level for reviewed RTX 3090 envelope in open layout with storage layout to recheck; G3 NOT APPLICABLE except expansion slot clearance; G4 NOT APPLICABLE; G5 PASS for ATX PSU mechanical fit; G6 NOT APPLICABLE; G7 PASS at documentation level with direct thermal validation required; G8 NOT APPLICABLE; G9 PASS at documentation level; G10 NOT APPLICABLE except front I/O device validation; G11 NOT APPLICABLE; G12 PASS; G13 PASS at documentation level; G14 PASS at documentation level; G15 PASS; G16 PASS; G17 PASS with final fan/storage/cooler plan visible as validation work.

Mandatory-gate rationale: Published dimensions support candidate eligibility, but length and layout documentation do not establish thermal, acoustic, or service validation.

| Criterion | Weight | Raw score | Weighted points | Criterion rationale | Evidence source IDs | Criterion evidence confidence |
| --------- | -----: | --------: | --------------: | ------------------- | ------------------- | ----------------------------- |
| Role-fit and architecture alignment | 20 | 4 | 16.0 | Flexible airflow/service case fits support-node role; final layout remains unvalidated. | S-CH-01 | MODERATE |
| Stability and reliability posture | 15 | 4 | 12.0 | Filters, layout, and documentation support maintainability; sustained operation is not directly tested here. | S-CH-01 | MODERATE |
| Linux-first compatibility | 12 | 3 | 7.2 | Passive chassis is weakly applicable; front I/O/device behavior depends on motherboard and OS validation. | S-CH-01 | MODERATE |
| Thermal and acoustic suitability | 10 | 4 | 8.0 | Airflow-oriented specifications are favorable, but no measured exact-build thermal/acoustic evidence exists. | S-CH-01 | MODERATE |
| Electrical and power-delivery suitability | 10 | 4 | 8.0 | ATX PSU clearance and routing support power integration; exact cable runs require validation. | S-CH-01 | MODERATE |
| Physical integration and serviceability | 8 | 4 | 6.4 | Strong documented clearances and access, but storage layout and exact GPU/cooler serviceability remain open. | S-CH-01 | MODERATE |
| Expansion and bounded-configurability support | 7 | 4 | 5.6 | Supports multiple form factors, fan/radiator positions, and storage options; exact topology remains later work. | S-CH-01 | MODERATE |
| Validation burden and evidence quality | 6 | 4 | 4.8 | Manufacturer technical documentation is useful; direct thermal/acoustic validation remains required. | S-CH-01 | MODERATE |
| Lifecycle, firmware, and support posture | 5 | 3 | 3.0 | Chassis has no firmware; lifecycle is documentation/replacement posture only and weakly applicable. | S-CH-01 | MODERATE |
| Supply continuity and replacement posture | 4 | 4 | 3.2 | Current official model documentation supports replacement research; no purchase guidance is inferred. | S-CH-01 | MODERATE |
| Windows-compatible workflow feasibility | 3 | 3 | 1.8 | OS criterion is weakly applicable to a chassis; front I/O behavior remains platform/OS dependent. | S-CH-01 | MODERATE |

Total weighted score: 76.0 / 100.

Evidence-confidence rating: MODERATE. Validation-status distinction: documentation review completed; direct thermal, acoustic, and service validation not performed. Candidate status: ELIGIBLE CANDIDATE; VALIDATION REQUIRED.

Source summary: Fractal Design official specifications and manual/download listing. Known strengths: GPU clearance, filters, service access, storage flexibility, fan/radiator support, cable space. Known tradeoffs: storage layout reduces GPU clearance; fan plan and acoustics unresolved. Known conflicts: none decisive. Unresolved questions: layout, fans, cooler, PSU cable routing, GPU support, storage, acoustics. Cross-component dependencies: RTX 3090 dimensions, motherboard form factor, cooler, PSU length, storage, fans. Required validation: CONFIGURATION REVIEW REQUIRED; THERMAL VALIDATION REQUIRED; LOAD/STABILITY VALIDATION REQUIRED; CLIENT-SPECIFIC VALIDATION REQUIRED for placement/acoustics. Research date: 2026-07-12.

Candidate-only boundary statement: Internal candidate research only; not final approval, not a purchase recommendation, no price or purchase authorization, and no Build Offering activation.

### CH-02 - Corsair 5000D AIRFLOW Black

Candidate identifier: CH-02. Manufacturer: Corsair. Exact model: 5000D AIRFLOW Tempered Glass Mid-Tower ATX PC Case, Black, SKU CC-9011210-WW. Hardware revision: exact production revision not verified. Component category: chassis/enclosure. Applicable micro blAIne role: focused backend / LoRA / RAG / support node.

Key official specifications: Mini-ITX, Micro-ATX, ATX, and E-ATX 305 x 277 mm support; 520 x 245 x 520 mm case dimensions; maximum GPU length 420 mm; maximum CPU cooler height 170 mm; maximum PSU length 250 mm; ATX PSU support; 7 horizontal + 2 vertical expansion slots; up to 10x 120 mm or 4x 140 mm fans; front/side/top radiator support; 25 mm cable-routing space; quick-start guide listed. Source: S-CH-02.

Mandatory-gate results: G1 PASS; G2 PASS at documentation level for reviewed RTX 3090 envelope with connector clearance still to check; G3 NOT APPLICABLE except slot clearance; G4 NOT APPLICABLE; G5 PASS for ATX PSU mechanical fit; G6 NOT APPLICABLE; G7 PASS at documentation level with direct thermal validation required; G8 NOT APPLICABLE; G9 PASS at documentation level; G10 NOT APPLICABLE except front I/O validation; G11 NOT APPLICABLE; G12 PASS; G13 PASS at documentation level; G14 PASS at documentation level; G15 PASS; G16 PASS; G17 PASS with final fan/radiator/storage plan visible as validation work.

Mandatory-gate rationale: Published clearance and fan/radiator options support candidate eligibility, but do not prove final thermal or acoustic performance.

| Criterion | Weight | Raw score | Weighted points | Criterion rationale | Evidence source IDs | Criterion evidence confidence |
| --------- | -----: | --------: | --------------: | ------------------- | ------------------- | ----------------------------- |
| Role-fit and architecture alignment | 20 | 4 | 16.0 | Airflow-oriented mid-tower fits a single RTX 3090 support node; exact layout remains unvalidated. | S-CH-02 | MODERATE |
| Stability and reliability posture | 15 | 4 | 12.0 | Fan/radiator capacity and cable routing support maintainability; sustained behavior is not measured here. | S-CH-02 | MODERATE |
| Linux-first compatibility | 12 | 3 | 7.2 | Chassis is weakly applicable to OS; front I/O depends on motherboard and Linux device support. | S-CH-02 | MODERATE |
| Thermal and acoustic suitability | 10 | 4 | 8.0 | Airflow design and fan capacity are favorable, but no measured exact-build thermals/acoustics are present. | S-CH-02 | MODERATE |
| Electrical and power-delivery suitability | 10 | 4 | 8.0 | PSU clearance and cable-management posture support power integration; exact cable routing remains open. | S-CH-02 | MODERATE |
| Physical integration and serviceability | 8 | 4 | 6.4 | Documented clearances are adequate; side-panel connector and GPU support need configuration review. | S-CH-02 | MODERATE |
| Expansion and bounded-configurability support | 7 | 3 | 4.2 | Supports common board and fan layouts; less flexible than the most modular chassis candidate. | S-CH-02 | MODERATE |
| Validation burden and evidence quality | 6 | 4 | 4.8 | Manufacturer specs are clear; direct thermal/acoustic/service validation remains required. | S-CH-02 | MODERATE |
| Lifecycle, firmware, and support posture | 5 | 3 | 3.0 | Firmware is not applicable; lifecycle is documentation/replacement posture only. | S-CH-02 | MODERATE |
| Supply continuity and replacement posture | 4 | 4 | 3.2 | Official model documentation supports replacement research; not sourcing guidance. | S-CH-02 | MODERATE |
| Windows-compatible workflow feasibility | 3 | 3 | 1.8 | OS criterion is weakly applicable; front I/O behavior remains platform/OS dependent. | S-CH-02 | MODERATE |

Total weighted score: 74.6 / 100.

Evidence-confidence rating: MODERATE. Validation-status distinction: documentation review completed; direct thermal, acoustic, and service validation not performed. Candidate status: ALTERNATE CANDIDATE; VALIDATION REQUIRED.

Source summary: Corsair official specifications and documentation listing; manufacturer page includes commerce elements, but only technical specifications were used. Known strengths: airflow front, fan/radiator support, 420 mm GPU length, 250 mm PSU length, cable-management system. Known tradeoffs: fan plan, cable bend space, and acoustics unresolved. Known conflicts: none decisive. Unresolved questions: fan plan, cooler, GPU support, cable clearance, storage, acoustics. Cross-component dependencies: RTX 3090 dimensions/connectors, motherboard form factor, cooler, PSU length/cables, fans. Required validation: CONFIGURATION REVIEW REQUIRED; THERMAL VALIDATION REQUIRED; LOAD/STABILITY VALIDATION REQUIRED; CLIENT-SPECIFIC VALIDATION REQUIRED for placement/acoustics. Research date: 2026-07-12.

Candidate-only boundary statement: Internal candidate research only; not final approval, not a purchase recommendation, no price or purchase authorization, and no Build Offering activation.

### CH-03 - Fractal Design Torrent Black Solid

Candidate identifier: CH-03. Manufacturer: Fractal Design. Exact model: Torrent Black Solid, product code FD-C-TOR1A-05. Hardware revision: exact production revision not verified. Component category: chassis/enclosure. Applicable micro blAIne role: focused backend / LoRA / RAG / support node with airflow-sensitive modifier.

Key official specifications: E-ATX, ATX, mATX, ITX, SSI-EEB, SSI-CEB support; ATX PSU; PSU max length 230 mm; GPU max length 461 mm total or 423 mm with front fan mounted; CPU cooler max height 188 mm; front and bottom radiator support; 32 mm cable-routing space; 7 expansion slots; front and bottom dust filters; included front 180 mm and bottom 140 mm fans on standard version; included GPU support bracket; manual and GPU support manual listed. Source: S-CH-03.

Mandatory-gate results: G1 PASS; G2 PASS at documentation level for reviewed RTX 3090 envelope; G3 NOT APPLICABLE except slot clearance; G4 NOT APPLICABLE; G5 PASS for ATX PSU mechanical fit with PSU length check required; G6 NOT APPLICABLE; G7 PASS at documentation level with direct thermal validation required; G8 NOT APPLICABLE; G9 PASS at documentation level; G10 NOT APPLICABLE except front I/O validation; G11 NOT APPLICABLE; G12 PASS; G13 PASS at documentation level; G14 PASS at documentation level; G15 PASS; G16 PASS; G17 PASS with top-PSU/cable/service constraints visible as validation work.

Mandatory-gate rationale: The case is eligible at documentation level for airflow-sensitive review, but airflow-oriented design and included fans are not measured validation.

| Criterion | Weight | Raw score | Weighted points | Criterion rationale | Evidence source IDs | Criterion evidence confidence |
| --------- | -----: | --------: | --------------: | ------------------- | ------------------- | ----------------------------- |
| Role-fit and architecture alignment | 20 | 4 | 16.0 | Strong airflow design aligns with sustained RTX 3090 support-node use; exact build remains unvalidated. | S-CH-03 | MODERATE |
| Stability and reliability posture | 15 | 4 | 12.0 | Included fans, filters, and GPU support help maintainability; long-run behavior is not directly tested here. | S-CH-03 | MODERATE |
| Linux-first compatibility | 12 | 3 | 7.2 | Chassis is weakly applicable to OS; front I/O depends on platform device support. | S-CH-03 | MODERATE |
| Thermal and acoustic suitability | 10 | 4 | 8.0 | Airflow specifications are favorable, but no measured exact-model or exact-build thermal/acoustic evidence is used. | S-CH-03 | MODERATE |
| Electrical and power-delivery suitability | 10 | 4 | 8.0 | PSU support and cable space support power planning; top-PSU routing must be validated. | S-CH-03 | MODERATE |
| Physical integration and serviceability | 8 | 4 | 6.4 | GPU support bracket and clearances help integration; top PSU and storage layout need direct review. | S-CH-03 | MODERATE |
| Expansion and bounded-configurability support | 7 | 3 | 4.2 | Supports large boards and fans, but storage and top-PSU layout constrain some configurations. | S-CH-03 | MODERATE |
| Validation burden and evidence quality | 6 | 4 | 4.8 | Official technical documentation is good; direct thermal/acoustic/service validation remains required. | S-CH-03 | MODERATE |
| Lifecycle, firmware, and support posture | 5 | 3 | 3.0 | Firmware is not applicable; lifecycle posture is documentation/replacement only. | S-CH-03 | MODERATE |
| Supply continuity and replacement posture | 4 | 4 | 3.2 | Official model documentation supports replacement-path research, not purchase guidance. | S-CH-03 | MODERATE |
| Windows-compatible workflow feasibility | 3 | 3 | 1.8 | OS criterion is weakly applicable; front I/O remains platform/OS dependent. | S-CH-03 | MODERATE |

Total weighted score: 74.6 / 100.

Evidence-confidence rating: MODERATE. Validation-status distinction: documentation review completed; direct thermal, acoustic, and service validation not performed. Candidate status: ALTERNATE CANDIDATE; VALIDATION REQUIRED.

Source summary: Fractal Design official specifications, manual listing, and GPU support manual listing. Known strengths: airflow, included fans, GPU support bracket, GPU/CPU clearance, cable space. Known tradeoffs: top PSU arrangement, fewer drive mounts than Meshify 2, large footprint. Known conflicts: none decisive. Unresolved questions: PSU cable routing, sustained load noise, storage topology, cooler, connector clearance. Cross-component dependencies: RTX 3090, PSU dimensions/cables, motherboard, storage, fan control. Required validation: CONFIGURATION REVIEW REQUIRED; THERMAL VALIDATION REQUIRED; LOAD/STABILITY VALIDATION REQUIRED; CLIENT-SPECIFIC VALIDATION REQUIRED for placement/acoustics. Research date: 2026-07-12.

Candidate-only boundary statement: Internal candidate research only; not final approval, not a purchase recommendation, no price or purchase authorization, and no Build Offering activation.

## 15. PSU candidate research

### PSU-01 - Seasonic VERTEX GX-1000 ATX 3.1

Candidate identifier: PSU-01. Manufacturer: Seasonic. Exact model: VERTEX GX-1000 ATX 3.1. Hardware revision: Seasonic notes the VERTEX line transitioned from 12VHPWR to 12V-2x6 connectors after the ATX standard update; exact shipped cable revision must be verified. Component category: PSU. Applicable micro blAIne role: one RTX 3090.

Key official specifications: 1000 W class in VERTEX GX ATX 3.1 series; ATX 3.1 and PCIe 5.1 compatibility; fully modular; 12V-2x6 cable; 135 mm FDB fan; Hybrid Silent Fan Control; OPP/OVP/UVP/SCP/OCP/OTP protections; 160 x 150 x 86 mm dimensions; Cybenetics efficiency/noise markings on manufacturer page; cable listing includes 3 PCIe 8/6-pin cables with one connector each for 1000 W class and 1 12V-2x6 cable; documents listed include datasheet, quick installation guide, and user manual. Source: S-PSU-01.

Mandatory-gate results: G1 PASS; G2 PASS at documentation level with chassis fit still required; G3 NOT APPLICABLE; G4 NOT APPLICABLE; G5 PASS at documentation level; G6 PASS at documentation level for RTX 3090 FE 2x8 and reviewed ASUS 3x8 patterns; G7 PASS at documentation level with thermal/acoustic validation required; G8 NOT APPLICABLE; G9 PASS at documentation level; G10 NOT APPLICABLE; G11 NOT APPLICABLE; G12 PASS; G13 PASS at documentation level; G14 PASS at documentation level; G15 PASS; G16 PASS; G17 PASS with cable revision verification visible as validation work.

Mandatory-gate rationale: The PSU is eligible at documentation level, but manufacturer wattage, protection, and cable claims are not measured transient/load validation.

| Criterion | Weight | Raw score | Weighted points | Criterion rationale | Evidence source IDs | Criterion evidence confidence |
| --------- | -----: | --------: | --------------: | ------------------- | ------------------- | ----------------------------- |
| Role-fit and architecture alignment | 20 | 4 | 16.0 | 1000 W class and cable posture align with one RTX 3090 support node; exact load behavior unvalidated. | S-PSU-01, S-RTX-01, S-RTX-02 | MODERATE |
| Stability and reliability posture | 15 | 4 | 12.0 | Protection list and documentation support reliability posture; measured regulation/ripple/stability evidence is absent. | S-PSU-01 | MODERATE |
| Linux-first compatibility | 12 | 3 | 7.2 | PSU is weakly applicable to OS; Linux monitoring depends on other devices and external instrumentation. | S-PSU-01 | MODERATE |
| Thermal and acoustic suitability | 10 | 4 | 8.0 | Fan mode and manufacturer noise markings are documented, but measured exact-load acoustics are absent. | S-PSU-01 | MODERATE |
| Electrical and power-delivery suitability | 10 | 4 | 8.0 | Cable count and ATX 3.1/PCIe 5.1 posture support eligibility; no measured transient/ripple validation is used. | S-PSU-01, S-RTX-01, S-RTX-02 | MODERATE |
| Physical integration and serviceability | 8 | 4 | 6.4 | 160 mm length and modular cables support fit; exact cable routing and revision must be inspected. | S-PSU-01 | MODERATE |
| Expansion and bounded-configurability support | 7 | 3 | 4.2 | Supports likely RTX 3090 cable patterns, but added storage/fans/peripherals remain later load planning. | S-PSU-01 | MODERATE |
| Validation burden and evidence quality | 6 | 4 | 4.8 | Manufacturer documentation is adequate for candidate research; direct load/transient/acoustic validation remains required. | S-PSU-01 | MODERATE |
| Lifecycle, firmware, and support posture | 5 | 4 | 4.0 | Current documentation and warranty/lifecycle statement support candidate tracking; not a blAIne warranty commitment. | S-PSU-01 | MODERATE |
| Supply continuity and replacement posture | 4 | 4 | 3.2 | Official model documentation supports replacement-path research; no sourcing guidance is inferred. | S-PSU-01 | MODERATE |
| Windows-compatible workflow feasibility | 3 | 3 | 1.8 | OS criterion is weakly applicable; PSU behavior is not Windows-specific. | S-PSU-01 | MODERATE |

Total weighted score: 75.6 / 100.

Evidence-confidence rating: MODERATE. Validation-status distinction: documentation review completed; direct transient, acoustic, load, cable, and exact-configuration validation not performed. Candidate status: ELIGIBLE CANDIDATE; VALIDATION REQUIRED.

Source summary: Seasonic official specification, cable listing, protection features, lifecycle/warranty statement, and documentation listing. Known strengths: three independent PCIe 8-pin cables, ATX 3.1/PCIe 5.1 posture, protection list, compact 160 mm length. Known tradeoffs: exact cable revision must be verified; manufacturer claims are not direct transient testing. Known conflicts: none decisive. Unresolved questions: exact cable package, GPU connector pattern, acoustics, transient behavior, cable routing. Cross-component dependencies: RTX 3090, CPU, chassis, cable routing, storage/fan/accessory load. Required validation: DOCUMENTATION REVIEW REQUIRED; CONFIGURATION REVIEW REQUIRED; BENCH VALIDATION REQUIRED; LOAD/STABILITY VALIDATION REQUIRED; THERMAL VALIDATION REQUIRED. Research date: 2026-07-12.

Candidate-only boundary statement: Internal candidate research only; not final approval, not a purchase recommendation, no price or purchase authorization, and no Build Offering activation.

### PSU-02 - be quiet! Straight Power 12 1200W BN517

Candidate identifier: PSU-02. Manufacturer: be quiet!. Exact model: Straight Power 12 1200W, article number BN517. Hardware revision: exact production revision not verified. Component category: PSU. Applicable micro blAIne role: one RTX 3090 with acoustic/power-headroom modifier.

Key official specifications: 1200 W, ATX 3.1, support for PCIe 5.1 GPUs and GPUs with 6+2-pin connectors, power-excursion handling claim, 80 PLUS Platinum efficiency statement, Silent Wings 135 mm fan, single high-performance 12 V rail, Japanese 105 C capacitors, modular cable management, 10-year manufacturer warranty, article number BN517. Source: S-PSU-02.

Mandatory-gate results: G1 PASS; G2 PASS at documentation level with chassis fit still required; G3 NOT APPLICABLE; G4 NOT APPLICABLE; G5 PASS at documentation level; G6 UNKNOWN because exact independent PCIe cable count was not captured; G7 PASS at documentation level with thermal/acoustic validation required; G8 NOT APPLICABLE; G9 PASS at documentation level; G10 NOT APPLICABLE; G11 NOT APPLICABLE; G12 PASS with overhead caveat recorded separately; G13 PASS at documentation level; G14 PASS at documentation level; G15 PASS; G16 PASS; G17 UNKNOWN because exact cable table and revision-specific connector package were not fully captured.

Mandatory-gate rationale: The PSU is plausible, but connector/cable evidence is incomplete for the reviewed RTX 3090 3x8-pin implementation envelope. CONDITIONAL CANDIDATE is the controlling status.

| Criterion | Weight | Raw score | Weighted points | Criterion rationale | Evidence source IDs | Criterion evidence confidence |
| --------- | -----: | --------: | --------------: | ------------------- | ------------------- | ----------------------------- |
| Role-fit and architecture alignment | 20 | 3 | 12.0 | High headroom is plausible but may exceed default micro role; exact cable evidence is incomplete. | S-PSU-02, S-RTX-01, S-RTX-02 | MODERATE |
| Stability and reliability posture | 15 | 4 | 12.0 | Manufacturer documentation lists protections and capacitors; measured regulation/ripple/stability evidence is absent. | S-PSU-02 | MODERATE |
| Linux-first compatibility | 12 | 3 | 7.2 | PSU is weakly applicable to OS; Linux monitoring depends on other devices/instrumentation. | S-PSU-02 | MODERATE |
| Thermal and acoustic suitability | 10 | 4 | 8.0 | Acoustic-oriented fan claims are documented, but measured exact-load acoustics are absent. | S-PSU-02 | MODERATE |
| Electrical and power-delivery suitability | 10 | 4 | 8.0 | ATX 3.1 and power-excursion posture support eligibility, but exact cable count and measured transient behavior are unresolved. | S-PSU-02 | MODERATE |
| Physical integration and serviceability | 8 | 4 | 6.4 | Modular cabling supports serviceability, but exact physical length and routing need verification. | S-PSU-02 | MODERATE |
| Expansion and bounded-configurability support | 7 | 3 | 4.2 | High wattage supports expansion, but connector-table uncertainty limits confidence. | S-PSU-02 | LOW to MODERATE |
| Validation burden and evidence quality | 6 | 4 | 4.8 | Official specs are usable, but cable, load, acoustic, and transient validation remain required. | S-PSU-02 | MODERATE |
| Lifecycle, firmware, and support posture | 5 | 4 | 4.0 | Warranty/lifecycle documentation supports candidate tracking, not a blAIne warranty commitment. | S-PSU-02 | MODERATE |
| Supply continuity and replacement posture | 4 | 4 | 3.2 | Official model page supports replacement-path research; no sourcing guidance is inferred. | S-PSU-02 | MODERATE |
| Windows-compatible workflow feasibility | 3 | 3 | 1.8 | OS criterion is weakly applicable; PSU behavior is not Windows-specific. | S-PSU-02 | MODERATE |

Total weighted score: 71.6 / 100.

Evidence-confidence rating: MODERATE for official specifications; LOW to MODERATE for exact cable topology. Validation-status distinction: documentation review partially completed; direct transient, acoustic, load, cable, and exact-configuration validation not performed. Candidate status: CONDITIONAL CANDIDATE; ALTERNATE CANDIDATE; VALIDATION REQUIRED.

Source summary: be quiet! official product page. Known strengths: ATX 3.1 posture, power-excursion claim, efficiency statement, acoustic focus, single 12 V rail, capacitor quality claim. Known tradeoffs: larger wattage than default role may require justification; exact cable package and routing require verification. Known conflicts: no decisive conflict, but connector evidence gap controls advancement. Unresolved questions: independent PCIe 6+2 cable count, included 12V-2x6 cable, physical length, acoustics, transient behavior. Cross-component dependencies: RTX 3090 connector pattern, chassis, cable routing, CPU, fan/storage/accessory load. Required validation: DOCUMENTATION REVIEW REQUIRED; CONFIGURATION REVIEW REQUIRED; BENCH VALIDATION REQUIRED; LOAD/STABILITY VALIDATION REQUIRED; THERMAL VALIDATION REQUIRED.

Candidate-only boundary statement: Internal candidate research only; not final approval, not a purchase recommendation, no price or purchase authorization, and no Build Offering activation.

## 16. Mandatory-gate summary

| Candidate | Gate outcome summary | Advancement implication |
| --- | --- | --- |
| CPU-01 AMD Ryzen 9 7900 | No failed or UNKNOWN gates; validation still required | Eligible for continued category research |
| CPU-02 AMD Ryzen 9 7900X | No failed or UNKNOWN gates; thermal burden visible in rationale | Alternate, validation required |
| CPU-03 AMD Ryzen 7 9700X | No failed or UNKNOWN gates; service-concurrency limitation visible in rationale | Alternate, validation required |
| MB-01 ASRock Rack B650D4U-2L2T/BCM | G7, G10, and G11 are UNKNOWN | Conditional, validation required |
| MB-02 ASUS ProArt X870E-CREATOR WIFI | G7 and G10 are UNKNOWN | Conditional; alternate descriptor preserved; validation required |
| MB-03 ASUS PRIME X670E-PRO WIFI | G7 and G10 are UNKNOWN | Conditional, validation required |
| CH-01 Fractal Meshify 2 Black Solid | No failed or UNKNOWN gates; layout and thermal validation required | Eligible, validation required |
| CH-02 Corsair 5000D AIRFLOW Black | No failed or UNKNOWN gates; layout and thermal validation required | Alternate, validation required |
| CH-03 Fractal Torrent Black Solid | No failed or UNKNOWN gates; cable/service/thermal validation required | Alternate, validation required |
| PSU-01 Seasonic VERTEX GX-1000 ATX 3.1 | No failed or UNKNOWN gates; cable revision and load validation required | Eligible, validation required |
| PSU-02 be quiet! Straight Power 12 1200W BN517 | G6 and G17 are UNKNOWN | Conditional; alternate descriptor preserved; validation required |

UNKNOWN is not treated as PASS. No failed gate is overridden by weighted score. No gate value uses CONDITIONAL, PASS AS CONDITIONAL, PARTIAL PASS, or any hybrid value.

## 17. Weighted-score summary

Rubric weights remain unchanged: 20 + 15 + 12 + 10 + 10 + 8 + 7 + 6 + 5 + 4 + 3 = 100.

| Category | Candidate | Previous total | Refined total | Evidence confidence | Status |
| --- | --- | ---: | ---: | --- | --- |
| CPU/platform | AMD Ryzen 9 7900 | 85.4 | 79.4 | MODERATE | ELIGIBLE CANDIDATE; VALIDATION REQUIRED |
| CPU/platform | AMD Ryzen 9 7900X | 73.8 | 73.8 | MODERATE | ALTERNATE CANDIDATE; VALIDATION REQUIRED |
| CPU/platform | AMD Ryzen 7 9700X | 80.0 | 78.0 | MODERATE | ALTERNATE CANDIDATE; VALIDATION REQUIRED |
| Motherboard/platform | ASRock Rack B650D4U-2L2T/BCM | 71.0 | 71.0 | MODERATE overall; Linux LOW to MODERATE | CONDITIONAL CANDIDATE; VALIDATION REQUIRED |
| Motherboard/platform | ASUS ProArt X870E-CREATOR WIFI | 72.8 | 71.4 | MODERATE overall; Linux LOW to MODERATE | CONDITIONAL CANDIDATE; ALTERNATE CANDIDATE; VALIDATION REQUIRED |
| Motherboard/platform | ASUS PRIME X670E-PRO WIFI | 61.6 | 61.6 | MODERATE overall; Linux LOW to MODERATE | CONDITIONAL CANDIDATE; VALIDATION REQUIRED |
| Chassis/enclosure | Fractal Meshify 2 Black Solid | 77.6 | 76.0 | MODERATE | ELIGIBLE CANDIDATE; VALIDATION REQUIRED |
| Chassis/enclosure | Corsair 5000D AIRFLOW Black | 74.6 | 74.6 | MODERATE | ALTERNATE CANDIDATE; VALIDATION REQUIRED |
| Chassis/enclosure | Fractal Torrent Black Solid | 76.6 | 74.6 | MODERATE | ALTERNATE CANDIDATE; VALIDATION REQUIRED |
| PSU | Seasonic VERTEX GX-1000 ATX 3.1 | 77.6 | 75.6 | MODERATE | ELIGIBLE CANDIDATE; VALIDATION REQUIRED |
| PSU | be quiet! Straight Power 12 1200W BN517 | 73.6 | 71.6 | MODERATE with cable-topology gap | CONDITIONAL CANDIDATE; ALTERNATE CANDIDATE; VALIDATION REQUIRED |

Small score differences do not create false certainty. Category-level status remains provisional. No whole-build preferred status is assigned. No raw score of 5 remains after rubric-alignment refinement because the existing evidence does not provide HIGH criterion-level evidence or direct controlled testing for any criterion.

## 18. Cross-category dependency analysis

CPU/platform and motherboard compatibility: All CPU candidates are AM5. MB-01, MB-02, and MB-03 document AM5 support for relevant Ryzen generations, but exact CPU support must be confirmed against the candidate CPU and BIOS version before advancement.

CPU power and thermal implications: CPU-01 and CPU-03 have lower default TDP than CPU-02. CPU-02's 170 W default TDP increases CPU cooler, chassis airflow, PSU headroom, and acoustic validation burden.

Motherboard form factor and chassis compatibility: MB-01 is microATX; MB-02 and MB-03 are ATX. All chassis candidates support mATX and ATX, but exact cable paths and slot placement remain configuration-dependent.

Motherboard GPU-slot position and chassis clearance: All motherboard candidates provide a primary full-length GPU slot, but exact slot position, RTX 3090 thickness, adjacent-slot obstruction, and GPU support hardware must be checked in a configuration review.

Motherboard M.2 and expansion posture: MB-01's one M.2 slot may require later storage topology compromises or add-in/NAS support. MB-02 has stronger M.2 posture but lane-sharing conditions. MB-03 has four M.2 slots but M.2_2/SATA sharing.

Motherboard networking and later add-in needs: MB-01 and MB-02 include 10GbE-class wired networking; MB-03 includes 2.5GbE only. Later high-speed networking needs may change motherboard ranking or require add-in lane review.

Representative RTX 3090 dimensions and chassis fit: The reviewed RTX 3090 envelope fits all chassis candidates by documented length in normal/open layouts, but exact future GPU variant may be larger and must be verified before any fit claim.

Representative RTX 3090 connector posture and chassis clearance: NVIDIA Founders Edition and ASUS partner examples show different connector patterns. Side-panel and cable-bend clearance must be checked in the exact case, PSU, and cable combination.

RTX 3090 plus CPU sustained-load implications for PSU candidates: PSU-01 remains an eligible documentation-level PSU candidate. PSU-02 remains conditional because cable topology evidence is incomplete for the reviewed 3x8-pin RTX 3090 envelope. CPU-02 increases headroom and acoustic burden compared with CPU-01 or CPU-03.

PSU dimensions and chassis compatibility: PSU-01 documents 160 mm length and fits all chassis candidates at specification level. PSU-02 physical length requires further documentation capture before final chassis fit status.

PSU cable topology and representative RTX 3090 connector needs: PSU-01 documents three PCIe 8-pin cables and one 12V-2x6 cable. PSU-02 documents support for PCIe 5.1 GPUs and 6+2-pin GPUs, but exact independent cable count remains a controlling research gap.

Airflow implications across chassis candidates: CH-03 has the strongest airflow-first posture by manufacturer documentation, but its thermal/acoustic score was reduced because no measured exact-build evidence is used. CH-01 has broad layout flexibility. CH-02 has practical airflow and cable management but requires a complete fan plan.

Later CPU-cooling dependencies: CPU cooler choice is not selected in Phase 1. CPU-02 is most sensitive to cooler selection.

Later memory dependencies: Memory capacity, QVL, topology, ECC behavior, speed, and stability remain unresolved.

Later storage dependencies: Storage device count, M.2 lane sharing, SATA use, thermal behavior, and NAS/high-speed networking needs remain unresolved.

Later Linux device-validation dependencies: Motherboard NICs, Wi-Fi, Bluetooth, USB4, sensors, fan control, storage devices, and NVIDIA driver/runtime behavior all require direct Linux validation.

No final compatibility claim is made while dependent components remain unselected.

## 19. Provisional architecture paths

### Path A: Provisional Service-Oriented Path

Candidate combination: CPU-01 AMD Ryzen 9 7900; MB-01 ASRock Rack B650D4U-2L2T/BCM; CH-01 Fractal Meshify 2; PSU-01 Seasonic VERTEX GX-1000; RTX 3090 implementation constrained by reviewed FE and ASUS partner envelopes.

Intended emphasis: backend/support-node manageability, wired networking, ECC-capable posture, lower CPU default TDP, service access.

Known strengths: role fit, IPMI, 10GbE plus 1GbE, efficient CPU posture, chassis flexibility, PSU cable posture for 3x8 RTX 3090 examples.

Known tradeoffs: MB-01 remains conditional due to UNKNOWN thermal/Linux/Windows-compatible gates; one M.2 slot may constrain storage; no direct validation has occurred.

Unresolved dependencies: memory, storage topology, CPU cooler, fan plan, GPU support hardware, Linux NIC/IPMI validation, exact RTX 3090 model.

Later research required: Phase 2 thermal/mechanical/power; Phase 3 memory/storage/networking; Phase 4 runtime/firmware.

Validation required: configuration, bench, thermal, load/stability, Linux, storage/network workflow.

Why provisional: It combines category candidates but does not complete memory, storage, cooling, fan, cabling, runtime, firmware, or validation work.

### Path B: Provisional Expansion-Oriented Path

Candidate combination: CPU-01 AMD Ryzen 9 7900 or CPU-03 AMD Ryzen 7 9700X; MB-02 ASUS ProArt X870E-CREATOR WIFI; CH-01 Fractal Meshify 2 or CH-02 Corsair 5000D AIRFLOW; PSU-01 Seasonic VERTEX GX-1000; RTX 3090 implementation constrained by reviewed FE and ASUS partner envelopes.

Intended emphasis: M.2/storage expansion, USB4, 10GbE plus 2.5GbE, broader creator/media modifier headroom if later justified.

Known strengths: expansion and I/O posture, active BIOS support, 256 GB memory capacity statement, storage and networking options.

Known tradeoffs: MB-02 is now explicitly CONDITIONAL CANDIDATE because thermal and Linux-first gates remain UNKNOWN; more platform overhead than default micro may require workload justification; Wi-Fi module variance and lane sharing remain visible.

Unresolved dependencies: exact CPU, memory QVL, storage lane plan, Linux network/Wi-Fi/USB4 validation, fan plan, exact RTX 3090.

Later research required: Phase 2 thermal/mechanical/power; Phase 3 memory/storage/networking; Phase 4 runtime/firmware.

Validation required: configuration, bench, Linux, storage/network, thermal, load/stability.

Why provisional: It is a category-level architecture path, not a coherent final build or bill of materials.

### Path C: Provisional Airflow-Sensitive Path

Candidate combination: CPU-03 AMD Ryzen 7 9700X or CPU-01 AMD Ryzen 9 7900; MB-02 ASUS ProArt X870E-CREATOR WIFI or MB-03 ASUS PRIME X670E-PRO WIFI; CH-03 Fractal Torrent; PSU-01 Seasonic VERTEX GX-1000 or PSU-02 be quiet! Straight Power 12 1200W; RTX 3090 implementation constrained by reviewed FE and ASUS partner envelopes.

Intended emphasis: direct airflow and lower thermal risk for sustained RTX 3090 operation.

Known strengths: documented airflow posture, included GPU support bracket, GPU clearance, efficient CPU options.

Known tradeoffs: CH-03 thermal/acoustic score was reduced because documentation is not measured behavior; MB-02 and MB-03 are conditional because Linux-first and thermal gates remain UNKNOWN; PSU-02 is conditional because connector/cable evidence is incomplete.

Unresolved dependencies: exact motherboard, exact PSU cable set, CPU cooler, fan control, storage topology, Linux devices, exact RTX 3090.

Later research required: Phase 2 thermal/mechanical/power; Phase 3 memory/storage/networking; Phase 4 runtime/firmware.

Validation required: configuration, bench, thermal, acoustic, load/stability, Linux.

Why provisional: The path is not final and does not resolve memory, storage, cooling, cabling, firmware, runtime, or validation.

## 20. Rejected or excluded candidates

No formal Phase 1 candidate was rejected after full candidate scoring in this artifact.

Excluded as non-candidates for this batch:

- Replacement GPU classes such as RTX 4090, RTX 5090, workstation GPUs, or lower GPU classes. Decisive reason: the micro blAIne class anchor is one RTX 3090.
- Dual-GPU platforms selected solely for expansion prestige. Decisive reason: no dual-GPU requirement exists for micro blAIne, and unsupported dual-GPU overhead conflicts with role-fit design.
- Retailer or marketplace listings for all categories. Decisive reason: retailer and marketplace descriptions are not authoritative technical evidence for this batch.

These exclusions are not product-quality judgments and do not establish final whole-build decisions.

## 21. Research gaps

Research gaps recorded:

- unknown motherboard hardware-revision behavior
- incomplete direct Linux validation for integrated NICs, Wi-Fi, Bluetooth, USB4, sensors, and fan control
- incomplete firmware evidence for exact future CPU/motherboard pairings beyond official BIOS listings
- uncertain RTX 3090 variant dimensions beyond reviewed representative sources
- unresolved RTX 3090 used-component condition, thermal-pad condition, VBIOS, power-limit, and fan-wear risk
- unresolved CPU cooler clearance because CPU cooling is Phase 2
- unresolved memory topology, QVL, ECC behavior, and stability
- unresolved storage lane sharing, drive count, drive thermals, and storage-role topology
- unresolved combined CPU/GPU thermal behavior
- unresolved acoustic behavior
- unavailable direct testing of any exact future micro blAIne configuration
- no Tier 2 measured thermal, acoustic, ripple, voltage-regulation, or transient evidence was added in this refinement
- lifecycle uncertainty for prior-generation RTX 3090 implementations and exact partner models
- exact be quiet! Straight Power 12 1200W cable table not fully captured in this batch
- exact Seasonic cable revision must be verified because Seasonic notes a transition from 12VHPWR to 12V-2x6

## 22. Validation requirements

Phase 1 assigned validation tiers:

- DOCUMENTATION REVIEW REQUIRED
- CONFIGURATION REVIEW REQUIRED
- BENCH VALIDATION REQUIRED
- THERMAL VALIDATION REQUIRED
- LOAD/STABILITY VALIDATION REQUIRED
- LINUX VALIDATION REQUIRED
- WINDOWS-COMPATIBILITY VALIDATION REQUIRED if a Windows-compatible modifier is later declared
- STORAGE/NETWORK WORKFLOW VALIDATION REQUIRED
- CLIENT-SPECIFIC VALIDATION REQUIRED for placement, acoustics, power environment, and workload modifiers

No direct validation was performed in this artifact.

Validation must later include RTX 3090 sustained-load behavior, GPU temperature and GPU memory temperature where observable, CPU and GPU combined load, PSU cable inspection and independent GPU cable runs, transient and sustained-load review, memory stability, storage thermal behavior, network behavior, Linux driver/runtime behavior, model-loading behavior, LoRA workflow behavior, RAG workflow behavior, service-node behavior, restart and recovery behavior, and monitoring visibility.

Candidates with UNKNOWN mandatory gates require resolution before ordinary advancement: MB-01, MB-02, MB-03, and PSU-02.

## 23. Source register

| Source ID | Source title | Publisher | Source tier | Publication or revision date where available | Access date | Exact model or topic supported | Direct URL | Claims supported | Limitations | Evidence-confidence effect |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| S-CPU-01 | AMD Ryzen 9 7900 | AMD | Tier 1 | Launch date 2023-01-14 shown | 2026-07-12 | AMD Ryzen 9 7900 | https://www.amd.com/en/products/processors/desktops/ryzen/7000-series/amd-ryzen-9-7900.html | Cores, threads, AM5, TDP, PCIe 5.0, lanes, DDR5, ECC requires motherboard support, OS support | CPU documentation, not full system validation | Raises CPU-01 confidence to MODERATE |
| S-CPU-02 | AMD Ryzen 9 7900X Desktop Processor | AMD | Tier 1 | Launch date 2022-09-27 shown | 2026-07-12 | AMD Ryzen 9 7900X | https://www.amd.com/en/products/processors/desktops/ryzen/7000-series/amd-ryzen-9-7900x.html | Cores, threads, AM5, TDP, cooler note, DDR5, lanes, OS support | CPU documentation, not thermal validation | Raises CPU-02 confidence to MODERATE |
| S-CPU-03 | AMD Ryzen 7 9700X | AMD | Tier 1 | Launch date 2024-08-08 shown | 2026-07-12 | AMD Ryzen 7 9700X | https://www.amd.com/en/products/processors/desktops/ryzen/9000-series/amd-ryzen-7-9700x.html | Cores, threads, AM5, TDP, PCIe 5.0, lanes, DDR5, max memory, ECC requires motherboard support, OS support | CPU documentation, not workload validation | Raises CPU-03 confidence to MODERATE |
| S-MB-01 | B650D4U-2L2T/BCM | ASRock Rack | Tier 1 | Copyright 2026 page footer | 2026-07-12 | ASRock Rack B650D4U-2L2T/BCM | https://www.asrockrack.com/general/productdetail.asp?Model=B650D4U-2L2T%2FBCM | Form factor, CPU support family, DIMM posture, PCIe slots, M.2, SATA, 10GbE/1GbE, IPMI, support tabs | Detailed manual/QVL content not captured; Linux validation not shown | MODERATE for specs; LOW to MODERATE for Linux |
| S-MB-02 | ProArt X870E-CREATOR WIFI - Tech Specs | ASUS | Tier 1 | Current page, date not stated | 2026-07-12 | ASUS ProArt X870E-CREATOR WIFI | https://www.asus.com/motherboards-components/motherboards/proart/proart-x870e-creator-wifi/techspec/ | AM5, X870E, memory, PCIe slots, M.2, SATA, Ethernet, Wi-Fi module variance, USB, BIOS features, Windows OS statement | Specs may vary; not Linux validation | MODERATE for specs; LOW to MODERATE for Linux |
| S-MB-03 | ProArt X870E-CREATOR WIFI CPU Support | ASUS | Tier 1 | Current page, date not stated | 2026-07-12 | ProArt CPU support | https://www.asus.com/motherboards-components/motherboards/proart/proart-x870e-creator-wifi/helpdesk_qvl_cpu?model2Name=ProArt-X870E-CREATOR-WIFI | Candidate CPU support entries and validated BIOS notes | CPU support list, not full-system validation | Supports MB-02 compatibility confidence |
| S-MB-04 | ProArt X870E-CREATOR WIFI BIOS & Firmware | ASUS | Tier 1 | BIOS entries through 2026-06-26 | 2026-07-12 | ProArt BIOS support | https://www.asus.com/motherboards-components/motherboards/proart/proart-x870e-creator-wifi/helpdesk_bios?model2Name=ProArt-X870E-CREATOR-WIFI | BIOS history, AGESA updates, memory/stability notes, ECC speed limitation notes | Firmware docs, not validation | Supports lifecycle/firmware confidence |
| S-MB-05 | ProArt X870E-CREATOR WIFI Manual | ASUS | Tier 1 | Manual entries through 2025-08-08 | 2026-07-12 | ProArt manuals | https://www.asus.com/motherboards-components/motherboards/proart/proart-x870e-creator-wifi/helpdesk_manual?model2Name=ProArt-X870E-CREATOR-WIFI | Manual and technical update availability | Manual content not fully parsed | Supports documentation-quality confidence |
| S-MB-06 | PRIME X670E-PRO WIFI - Tech Specs | ASUS | Tier 1 | Current page, date not stated | 2026-07-12 | ASUS PRIME X670E-PRO WIFI | https://www.asus.com/motherboards-components/motherboards/prime/prime-x670e-pro-wifi/techspec/ | AM5, X670, memory, PCIe 5.0 x16, M.2/SATA sharing, Realtek 2.5GbE, Wi-Fi 6E, BIOS features, Windows OS statement | Specs may vary; not Linux validation | MODERATE for specs; LOW to MODERATE for Linux |
| S-MB-07 | PRIME X670E-PRO WIFI BIOS & Firmware | ASUS | Tier 1 | BIOS entries through 2026-07-02 | 2026-07-12 | PRIME BIOS support | https://www.asus.com/motherboards-components/motherboards/prime/prime-x670e-pro-wifi/helpdesk_bios?model2Name=PRIME-X670E-PRO-WIFI | BIOS history, AGESA updates, stability notes, ECC speed limitation notes | Firmware docs, not validation | Supports lifecycle/firmware confidence |
| S-MB-08 | PRIME X670E-PRO WIFI Manual | ASUS | Tier 1 | Manual entries current page | 2026-07-12 | PRIME manuals | https://www.asus.com/motherboards-components/motherboards/prime/prime-x670e-pro-wifi/helpdesk_manual?model2Name=PRIME-X670E-PRO-WIFI | Manual availability | Manual content not fully parsed | Supports documentation-quality confidence |
| S-RTX-01 | 3090 & 3090 Ti Graphics Cards | NVIDIA | Tier 1 | Current page, date not stated | 2026-07-12 | NVIDIA GeForce RTX 3090 Founders Edition and RTX 3090 class | https://www.nvidia.com/en-us/geforce/graphics-cards/30-series/rtx-3090/ | 24 GB GDDR6X, PCIe Gen 4, FE dimensions, 350 W graphics card power, 750 W system-power note, 12-pin adapter path, AIC variation warning | Reference implementation, not every partner model | Defines fixed GPU-class envelope with limits |
| S-RTX-02 | ROG Strix GeForce RTX 3090 OC Edition 24GB - Tech Specs | ASUS ROG | Tier 1 | Current page, date not stated | 2026-07-12 | ROG-STRIX-RTX3090-O24G-GAMING representative RTX 3090 implementation | https://rog.asus.com/graphics-cards/graphics-cards/rog-strix/rog-strix-rtx3090-o24g-gaming-model/spec/ | Dimensions, 2.9-slot posture, 3x 8-pin connector pattern, PSU note | Representative only; not selected | Expands RTX 3090 implementation envelope |
| S-LINUX-01 | Aquantia Atlantic Network Driver | Linux kernel documentation | Tier 1 | Current docs, date not stated | 2026-07-12 | Linux AQtion/atlantic network driver evidence | https://www.kernel.org/doc/html/latest/networking/device_drivers/ethernet/aquantia/atlantic.html | Linux driver existence for AQtion family | Does not validate ASUS exact controller or board | Supports validation requirement without overstating Linux support |
| S-CH-01 | Meshify 2 Black Solid | Fractal Design | Tier 1 | Current page, date not stated | 2026-07-12 | Fractal Design Meshify 2 Black Solid FD-C-MES2A-01 | https://www.fractal-design.com/products/cases/meshify/meshify-2/black-solid/ | GPU clearance, PSU clearance, CPU cooler clearance, fan/radiator support, filters, manuals | Chassis docs, not thermal validation | Raises CH-01 confidence to MODERATE |
| S-CH-02 | 5000D AIRFLOW Tempered Glass Mid-Tower ATX PC Case - Black | Corsair | Tier 1 | Current page, date not stated | 2026-07-12 | Corsair 5000D AIRFLOW CC-9011210-WW | https://www.corsair.com/us/en/p/pc-cases/cc-9011210-ww/5000d-airflow-tempered-glass-mid-tower-atx-pc-case-black-cc-9011210-ww | GPU length, PSU length, CPU cooler height, fan/radiator support, form factors, quick-start guide | Manufacturer page includes commerce elements; only technical specs used | Raises CH-02 confidence to MODERATE |
| S-CH-03 | Torrent Black Solid | Fractal Design | Tier 1 | Current page, date not stated | 2026-07-12 | Fractal Design Torrent Black Solid FD-C-TOR1A-05 | https://www.fractal-design.com/products/cases/torrent/torrent/black-solid/ | GPU clearance, PSU length, CPU cooler height, fan support, filters, included GPU bracket, manuals | Chassis docs, not thermal validation | Raises CH-03 confidence to MODERATE |
| S-PSU-01 | VERTEX GX | Seasonic | Tier 1 | Current page, date not stated | 2026-07-12 | Seasonic VERTEX GX-1000 ATX 3.1 | https://seasonic.com/vertex-gx/ | ATX 3.1/PCIe 5.1 posture, cable list, protections, fan mode, dimensions, documentation listing, warranty statement | Manufacturer claims, not transient validation; cable revision must be checked | Raises PSU-01 confidence to MODERATE |
| S-PSU-02 | Straight Power 12 1200W | be quiet! | Tier 1 | Current page, date not stated | 2026-07-12 | be quiet! Straight Power 12 1200W BN517 | https://www.bequiet.com/en/powersupply/4108 | ATX 3.1, PCIe 5.1 support statement, 6+2-pin support, power-excursion claim, efficiency, fan, rail, capacitors, warranty | Full cable table not captured; manufacturer claims not direct validation | MODERATE for specs; LOW to MODERATE for cable topology |

Every material candidate claim in this artifact is tied to one or more source IDs. Manufacturer claims are treated as documentation evidence, not independent testing or direct validation.

## 24. Phase 1 conclusion

Phase 0 constraints were sufficiently established to permit Phase 1 platform-critical research.

Defensible candidates were found in each Phase 1 category:

- CPU/platform: three viable AM5 CPU/platform candidates were recorded.
- Motherboard/platform: three candidates were recorded, with Linux/device and revision validation requirements visible.
- Chassis/enclosure: three candidates were recorded.
- PSU: two candidates were recorded.
- RTX 3090 implementation constraints were researched without selecting a final RTX 3090 implementation or replacing the GPU class.

Candidate statuses remain provisional and category-level. Controlling conditional statuses are now explicit for MB-01, MB-02, MB-03, and PSU-02 because applicable mandatory gates remain UNKNOWN. Three provisional architecture paths can be preserved for later review, with conditional dependencies visible. They are not final configurations, not bills of materials, and not whole-build preferred candidates.

Whole-build completion is prevented by unresolved CPU cooling, memory, storage, fan/airflow, GPU support hardware, cabling, Linux device validation, firmware validation, exact RTX 3090 selection, direct thermal validation, direct load validation, and role-specific workload validation.

No final micro blAIne parts configuration has been approved. Later research phases remain required.

## 25. Next research phase

Recommended next phase:

Phase 2 — thermal, mechanical, and power integration research

The next batch should research actual candidates for CPU cooling, case fans and airflow, GPU support hardware, cabling and connector implementation, physical serviceability, storage cooling implications, and combined thermal and power integration.

It must use the Phase 1 results without treating them as final approval.

## 26. Candidate-only and non-authorization statement

This artifact is internal candidate-only research.

Named candidates are not final selections. Category-level candidates are not whole-build candidates. Provisional architecture paths are not final configurations.

This artifact is not a final parts manifest, final bill of materials, purchase list, pricing artifact, retailer recommendation, retailer link list, marketplace path, affiliate path, procurement instruction, hardware purchasing authorization, hardware sales authorization, client-facing offer, quote, proposal, contract, delivery authorization, installation authorization, setup authorization, software setup authorization, driver setup authorization, remote administration authorization, managed IT authorization, support authorization, warranty or repair commitment, performance guarantee, model compatibility guarantee, production deployment authorization, or Build Offering activation.

No sale is authorized.
