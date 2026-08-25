# Local AI Workstation micro blAIne Phase 3 Supporting Architecture Research Review v1

## 1. Purpose

This governance review authorizes a Phase 3 internal research batch for memory, storage, networking, and supporting architecture candidates in the formal standard micro blAIne track.

It does not approve final parts, a final configuration, a bill of materials, pricing, procurement, hardware sales, installation, setup, support, production deployment, or Build Offering activation.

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
- docs/engagement/local_ai_workstation_micro_blaine_phase_2_thermal_mechanical_power_candidate_research_v1.md
- docs/engagement/local_ai_workstation_micro_blaine_phase_2_provisional_path_integration_matrix_v1.md
- docs/governance/local_ai_workstation_micro_blaine_phase_2_integration_research_review_v1.md
- docs/governance/local_ai_workstation_micro_blaine_phase_2_integration_research_claim_boundary_v1.md
- docs/engagement/local_ai_workstation_blAIne_single_gpu_path_requirement_depth_v1.md
- docs/engagement/local_ai_workstation_blAIne_six_build_standard_architecture_requirements_v1.md
- docs/engagement/local_ai_workstation_blAIne_standard_parts_philosophy_v1.md
- docs/engagement/local_ai_workstation_owner_prototype_disposition_path_v1.md
- candidate-parts manifest authorization artifacts
- candidate-parts manifest structure artifacts
- current Local AI Workstation non-authorization artifacts

No source conflict was identified that changes the Phase 3 research boundary.

## 3. Current Authorization State

Internal candidate-parts manifest research remains authorized.

Phase 0 established formal micro blAIne constraints. Phase 1 named platform-critical candidates. Phase 2 named thermal, mechanical, airflow, GPU-support, and PSU-native cabling candidates and preserved path-level uncertainty.

Phase 3 may name actual memory, storage, networking, and supporting-architecture candidates. It may not approve final parts or a complete build.

## 4. Review Question

Is the Local AI Workstation / blAIne design track ready to perform evidence-backed memory, storage, networking, and supporting-architecture candidate research against the committed Phase 1 and Phase 2 micro blAIne paths?

## 5. Review Decision

Yes. The existing platform and integration research is sufficient to perform Phase 3 candidate research.

The review decision establishes:

- actual Phase 3 candidates may be named
- memory must be evaluated by exact topology and motherboard path
- ECC-capable does not mean validated ECC correction
- storage must be evaluated by role and sustained behavior, not only peak speed
- networking must be evaluated by exact controller and Linux-first posture
- driver existence is not exact-system validation
- storage sockets and expansion slots must be analyzed for sharing and thermal effects
- current external evidence is required
- mandatory gates precede weighted scoring
- UNKNOWN is not PASS
- Phase 3 may narrow or preserve paths
- Phase 3 does not create final whole-build approval
- operating-system, runtime, firmware, and direct-validation work remain required
- owner-owned parts receive no preference
- no commercial or deployment authorization is created

## 6. Why Phase 3 Is Required

Phase 0 left memory capacity, storage topology, and networking posture open.

Phase 1 identified that MB-01 has one M.2 slot and integrated 10GbE, MB-02 has stronger M.2 expansion with lane-sharing conditions and integrated 10GbE, and MB-03 has multiple M.2 slots but only 2.5GbE-class wired networking.

Phase 2 carried memory height, M.2 thermals, storage layout, networking, Linux device behavior, and storage/network workflow validation into Phase 3.

## 7. Why Memory, Storage, And Networking Must Be Integrated

Memory capacity affects CPU-cooler clearance, memory training, ECC posture, Linux observability, and future expansion.

Storage device count affects M.2 heat, lane sharing, SATA availability, service access, and network-storage dependency.

Networking affects whether local NVMe capacity can remain bounded or whether NAS/shared-storage workflows require integrated 10GbE or an add-in adapter.

These categories cannot be evaluated as unrelated parts.

## 8. Why Phase 2 Path Viability Is Insufficient

Phase 2 established thermal, mechanical, airflow, GPU-support, and power-cabling integration candidates, but it did not resolve memory topology, storage roles, M.2 placement, lane-sharing effects, integrated controller behavior, or optional add-in networking.

A path that is thermally plausible can still fail or become conditional because of M.2 conflict, insufficient storage role separation, inaccessible DIMMs, uncertain ECC operation, or Linux networking uncertainty.

## 9. Relationship To The Candidate-Parts Selection Rubric

The committed rubric remains unchanged.

Every named Phase 3 candidate must use the mandatory eligibility gates, the eleven weighted criteria, evidence-confidence ratings, validation-status distinction, and candidate-only status language.

UNKNOWN remains not PASS. A weighted score cannot override a failed gate.

## 10. Relationship To The Micro blAIne Research Protocol

The protocol defines Phase 3 as memory, boot/runtime storage, model/dataset/cache/workspace storage, additional storage posture, networking, optional high-speed networking, expansion devices, and necessary cabling or accessories.

This review keeps Phase 3 within that boundary and stops before Phase 4 runtime and firmware feasibility.

## 11. Relationship To The Phase 0 Constraints Record

The standing formal micro blAIne definition remains:

- class: micro blAIne
- GPU anchor: one RTX 3090
- role fit: focused backend / LoRA / RAG / support node
- architecture path: formal single-GPU blAIne class
- runtime posture: Linux-first
- Windows-compatible posture: separately evaluated client-preference path
- design posture: GPU-first, role-fit, bounded-configurable
- product relationship: formal blAIne design, not a generic custom PC
- hierarchy relationship: not an entry-level product and not the bottom of a good / better / best ladder

The memory floor remains 64 GB. A 128 GB posture remains recommended where RAG, indexes, datasets, local services, LoRA/backend tasks, or heavier multitasking justify it.

## 12. Relationship To Phase 1 Platform Candidates

Phase 3 must evaluate memory, storage, and networking against:

- CPU-01 AMD Ryzen 9 7900
- CPU-02 AMD Ryzen 9 7900X, preserved only as prior context
- CPU-03 AMD Ryzen 7 9700X
- MB-01 ASRock Rack B650D4U-2L2T/BCM
- MB-02 ASUS ProArt X870E-CREATOR WIFI
- MB-03 ASUS PRIME X670E-PRO WIFI
- CH-01 Fractal Design Meshify 2 Black Solid
- CH-02 Corsair 5000D AIRFLOW Black
- CH-03 Fractal Design Torrent Black Solid
- PSU-01 Seasonic VERTEX GX-1000 ATX 3.1
- PSU-02 be quiet! Straight Power 12 1200W BN517
- representative RTX 3090 FE and 3x8-pin partner envelopes

No Phase 1 artifact is amended or rescored.

## 13. Relationship To Phase 2 Integration Findings

Phase 3 must preserve:

- Path A held for a Phase 2 mATX GPU-support research gap
- Path B conditionally preserved
- Path C conditionally preserved
- PSU-01/PWR-01 as the better-documented native RTX 3090 cable path
- PSU-02/PWR-02 held for exact cable-topology research when a 3x8 RTX 3090 is considered
- memory height, DIMM access, M.2 thermal behavior, storage layout, fan-control behavior, Linux device behavior, and direct validation as unresolved dependencies

Phase 3 records effects additively only.

## 14. Relationship To Provisional Architecture Paths

Phase 3 may show that supporting architecture converges across surviving paths.

It must not silently reactivate Path A, force every path to survive, manufacture differences to preserve all paths, or create a final whole-build ranking.

## 15. Relationship To Later Phase 4 Research

Phase 4 remains required for runtime, firmware, Linux-first, and Windows-compatible feasibility research.

Phase 3 may identify Linux driver posture and firmware dependencies, but it does not install an operating system, configure a runtime stack, approve BIOS settings, or validate exact device behavior.

## 16. Relationship To Owner-Owned Inventory

The formal standard micro blAIne path remains separate from owner-owned partial prototype inventory.

Ownership does not establish suitability and must not create candidate preference.

## 17. Relationship To Build Offering

This review does not activate Build Offering.

It does not create a quote, proposal, contract, purchase list, sales offer, procurement plan, hardware-sales authorization, installation authorization, support authorization, warranty promise, or deployment authorization.

## 18. Non-Authorization Statement

This governance artifact authorizes only internal Phase 3 candidate research.

No final memory kit, SSD, network adapter, storage topology, network topology, complete architecture, bill of materials, operating-system installation, runtime stack, firmware configuration, or whole-build configuration is approved.

## 19. Next Recommended Work

After Phase 3 is committed, the next recommended work is:

Phase 4 - runtime, firmware, Linux-first, and Windows-compatible feasibility research

This recommendation does not imply Phase 4 completion or final build approval.
