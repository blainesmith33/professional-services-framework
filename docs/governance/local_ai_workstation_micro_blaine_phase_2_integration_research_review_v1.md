# Local AI Workstation micro blAIne Phase 2 Integration Research Review v1

## 1. Purpose

This review determines whether the Local AI Workstation / blAIne design track is ready to perform the next coherent micro blAIne candidate-research batch:

micro blAIne Phase 2 Thermal, Mechanical, and Power Integration Candidate Research v1.

The batch is intended to test committed Phase 1 platform candidates and provisional architecture paths against CPU-cooling, chassis-airflow, GPU-support, PSU-native power-cabling, fan-control, thermal-interface, mechanical-clearance, and serviceability requirements.

This review authorizes only internal candidate research under the existing candidate-only boundary.

## 2. Source Context

This review is grounded in the latest committed repository state, including:

- docs/governance/local_ai_workstation_codex_prompt_contract_v1.md
- docs/engagement/local_ai_workstation_blAIne_candidate_parts_selection_rubric_v1.md
- docs/governance/local_ai_workstation_candidate_parts_selection_rubric_review_v1.md
- docs/governance/local_ai_workstation_candidate_parts_selection_rubric_claim_boundary_v1.md
- docs/engagement/local_ai_workstation_micro_blaine_candidate_manifest_research_protocol_v1.md
- docs/governance/local_ai_workstation_micro_blaine_candidate_manifest_scope_review_v1.md
- docs/governance/local_ai_workstation_micro_blaine_candidate_manifest_scope_claim_boundary_v1.md
- docs/engagement/local_ai_workstation_micro_blaine_formal_constraints_record_v1.md
- docs/engagement/local_ai_workstation_micro_blaine_platform_critical_candidate_research_v1.md
- docs/governance/local_ai_workstation_micro_blaine_phase_0_1_candidate_research_review_v1.md
- docs/governance/local_ai_workstation_micro_blaine_phase_0_1_candidate_research_claim_boundary_v1.md
- docs/engagement/local_ai_workstation_blAIne_single_gpu_path_requirement_depth_v1.md
- docs/engagement/local_ai_workstation_blAIne_six_build_standard_architecture_requirements_v1.md
- docs/engagement/local_ai_workstation_blAIne_standard_parts_philosophy_v1.md
- docs/engagement/local_ai_workstation_owner_prototype_disposition_path_v1.md
- candidate-parts manifest authorization artifacts
- candidate-parts manifest structure artifacts
- current Local AI Workstation non-authorization artifacts

No governing conflict was found that blocks Phase 2. The latest explicit governing state permits internal candidate-only research and actual Phase 2 candidate naming, while preserving non-authorization boundaries.

## 3. Current Authorization State

The candidate-parts authorization checkpoint is present:

b196d5166437ed2e2c92570bacf48d8b4e88ea55 Authorize blAIne candidate parts manifest drafting

The candidate-parts selection-rubric checkpoint is present:

dea5a4a2ae098b58c6285af7538c65ec6f8defe5 Define blAIne candidate parts selection rubric

The micro blAIne research-protocol checkpoint is present:

aa10aa2c145df1d7285867b69f4d364405badd10 Define micro blAIne candidate manifest research protocol

The Phase 0 and Phase 1 candidate-research checkpoint is present:

7f9d71e8fbd09b36ac87abcc8eec1a4d68bcb253 Record micro blAIne Phase 0 and Phase 1 candidate research

The authorization remains internal candidate-parts research and manifest drafting only. It does not approve final parts, create a complete build, create pricing, authorize procurement, authorize hardware sales, authorize setup, create support obligations, or activate the Build Offering.

## 4. Review Question

Is the Local AI Workstation / blAIne design track ready to perform evidence-backed thermal, mechanical, airflow, GPU-support, power-cabling, and serviceability integration research against the committed micro blAIne Phase 1 candidates?

## 5. Review Decision

Decision: YES, WITH CANDIDATE-ONLY AND NON-COMMERCIAL BOUNDARIES.

Phase 0 and Phase 1 provide sufficient platform context for Phase 2.

Phase 2 must test whether Phase 1 candidates remain viable when integrated.

Category-level Phase 1 eligibility does not prove combined thermal or mechanical viability.

Actual Phase 2 candidates may be named for CPU cooling, chassis fans and airflow components, GPU support, PSU-native RTX 3090 power cabling, fan hubs or control hardware where genuinely required, and thermal-interface materials where necessary to define installation posture.

Current external evidence is required.

Manufacturer documentation alone does not prove measured thermal or acoustic performance.

Mandatory gates precede weighted scoring.

UNKNOWN is not PASS.

Exact connector systems must not be conflated.

PSU cable interchangeability must not be assumed.

No whole-build candidate may be finally approved.

No final bill of materials may be created.

Later memory, storage, networking, runtime, firmware, direct thermal validation, direct acoustic validation, and full load validation phases remain required.

Owner-owned components receive no preference.

No commercial or deployment authorization is created.

## 6. Why Phase 2 Is Required

Phase 1 established CPU, motherboard, chassis, PSU, and representative RTX 3090 implementation candidates. It intentionally left CPU cooler selection, fan plan, airflow control, GPU support, power-cabling implementation, connector clearance, service access, and direct thermal/load behavior unresolved.

Those dependencies are not optional for a single RTX 3090 workstation. The RTX 3090 class creates sustained heat, high connector current, large-card mechanical loading, side-panel cable-bend constraints, and service-inspection requirements that must be tested against the exact supporting platform path.

## 7. Why Phase 1 Category Viability Is Insufficient

An individually plausible CPU, motherboard, chassis, or PSU can become unsuitable when combined with:

- a large dual-tower air cooler
- tall future memory modules
- a three-slot RTX 3090
- a 3x 8-pin partner RTX 3090
- a top-mounted PSU layout
- a bottom-intake fan plan
- a GPU support bracket
- side-panel cable bend limits
- service access needs

Phase 1 category scores therefore cannot be treated as completed integration.

## 8. Relationship To The Candidate-Parts Selection Rubric

Phase 2 must use:

docs/engagement/local_ai_workstation_blAIne_candidate_parts_selection_rubric_v1.md

The committed rubric requires mandatory eligibility gates before weighted scoring, the shared eleven-criterion 100-point scoring model, criterion-level rationale, source traceability, evidence-confidence separation, validation-status separation, unresolved-condition visibility, and non-authorization boundaries.

The rubric is not changed by this Phase 2 batch.

## 9. Relationship To The micro blAIne Research Protocol

Phase 2 follows the committed phase model in:

docs/engagement/local_ai_workstation_micro_blaine_candidate_manifest_research_protocol_v1.md

The protocol defines Phase 2 as thermal, mechanical, and power integration research. It also requires coherent cross-component review and prevents isolated component scoring from becoming whole-build approval.

## 10. Relationship To The Phase 0 Constraints Record

Phase 2 preserves the Phase 0 formal micro blAIne definition:

- class: micro blAIne
- GPU anchor: one RTX 3090
- role fit: focused backend / LoRA / RAG / support node
- architecture path: formal single-GPU blAIne class
- runtime posture: Linux-first
- Windows-compatible posture: separately evaluated client-preference path
- design posture: GPU-first, role-fit, bounded-configurable
- product relationship: formal blAIne design, not a generic custom PC
- hierarchy relationship: not an entry-level product and not the bottom of a good / better / best ladder

Phase 2 does not change class identity.

## 11. Relationship To Phase 1 Candidates

Phase 2 uses the committed Phase 1 candidates as research anchors:

- CPU-01 AMD Ryzen 9 7900
- CPU-02 AMD Ryzen 9 7900X
- CPU-03 AMD Ryzen 7 9700X
- MB-01 ASRock Rack B650D4U-2L2T/BCM
- MB-02 ASUS ProArt X870E-CREATOR WIFI
- MB-03 ASUS PRIME X670E-PRO WIFI
- CH-01 Fractal Design Meshify 2 Black Solid
- CH-02 Corsair 5000D AIRFLOW Black
- CH-03 Fractal Design Torrent Black Solid
- PSU-01 Seasonic VERTEX GX-1000 ATX 3.1
- PSU-02 be quiet! Straight Power 12 1200W BN517
- NVIDIA GeForce RTX 3090 Founders Edition representative implementation
- ASUS ROG Strix GeForce RTX 3090 OC Edition 24GB representative implementation

Phase 2 must not silently replace, rescore, amend, or overwrite Phase 1. Any Phase 2 effect on Phase 1 candidates is recorded additively in the Phase 2 integration matrix.

## 12. Relationship To Provisional Architecture Paths

Phase 2 preserves the Phase 1 path identities:

- Path A: Provisional Service-Oriented Path
- Path B: Provisional Expansion-Oriented Path
- Path C: Provisional Airflow-Sensitive Path

Phase 2 may preserve, conditionally preserve, hold, or exclude path combinations based on integration evidence. It must not turn any path into an approved final whole-build configuration.

## 13. Relationship To Later Phase 3 Research

Phase 2 stops before memory, boot/runtime storage, model/dataset/cache/workspace storage, additional storage devices, high-speed networking adapters, operating-system installation, runtime software, monitoring software, firmware configuration, and final whole-build selection.

Phase 3 remains necessary for memory, storage, networking, and supporting architecture candidate research.

## 14. Relationship To Owner-Owned Inventory

The formal standard micro blAIne path remains separate from the owner-owned partial prototype inventory.

Ownership must not create candidate preference.

Owner-owned parts may inform prototype learning only through their separate disposition path and must not define the standard architecture.

## 15. Relationship To Build Offering

The Build Offering remains a separate candidate track and remains unauthorized.

Phase 2 research may inform later governance only if later explicit authorization allows that path.

This review does not activate a public offer, inquiry path, pricing path, procurement path, hardware-sales path, installation path, setup path, support path, warranty path, guarantee path, or production-deployment path.

## 16. Non-Authorization Statement

This review does not select final parts.

It does not create a final parts manifest.

It does not create a final bill of materials.

It does not create a purchase list.

It does not recommend retailers.

It does not authorize pricing, procurement, hardware purchasing, hardware sales, delivery, installation, setup, software setup, driver setup, remote administration, managed IT, support, warranty, repair, guarantees, production deployment, or Build Offering activation.

No sale is authorized.

## 17. Next Recommended Work

After Phase 2 is committed, the next recommended research phase is:

Phase 3 — memory, storage, networking, and supporting architecture candidate research

This next-work statement does not imply Phase 3 completion, final parts approval, final build approval, procurement authorization, hardware sales authorization, or Build Offering activation.
