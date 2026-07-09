# Local AI Workstation Six-Build Standard Architecture Review v1

## Status

Governance review artifact.

## 1. Purpose

This review refocuses Local AI Workstation design work on the six formal blAIne workstation classes.

It reviews a standard architecture requirement posture for the line before exact future parts are selected.

## 2. Source Context

This review is based on:

- docs/services/professional_services_catalog_v23.md
- docs/governance/professional_services_catalog_v23_alignment_review_v1.md
- docs/governance/local_ai_workstation_parts_requirement_matrix_review_v1.md
- docs/engagement/local_ai_workstation_blAIne_parts_requirement_matrix_v1.md
- docs/governance/local_ai_workstation_parts_requirement_matrix_claim_boundary_v1.md
- docs/governance/local_ai_workstation_standard_parts_philosophy_review_v1.md
- docs/engagement/local_ai_workstation_blAIne_standard_parts_philosophy_v1.md
- docs/governance/local_ai_workstation_standard_parts_philosophy_claim_boundary_v1.md
- docs/governance/local_ai_workstation_hardware_architecture_requirements_review_v1.md
- docs/engagement/local_ai_workstation_blAIne_hardware_architecture_requirements_v1.md
- docs/governance/local_ai_workstation_hardware_architecture_claim_boundary_v1.md
- docs/governance/local_ai_workstation_candidate_parts_manifest_structure_review_v1.md
- docs/engagement/local_ai_workstation_blAIne_candidate_parts_manifest_structure_v1.md
- docs/governance/local_ai_workstation_candidate_parts_manifest_claim_boundary_v1.md
- docs/governance/local_ai_workstation_build_validation_boundary_review_v1.md
- docs/engagement/local_ai_workstation_blAIne_build_validation_boundary_v1.md
- docs/governance/local_ai_workstation_build_validation_claim_boundary_v1.md
- docs/governance/local_ai_workstation_build_offering_composition_model_review_v1.md
- docs/engagement/local_ai_workstation_blAIne_build_offering_composition_model_v1.md
- docs/governance/local_ai_workstation_build_offering_composition_claim_boundary_v1.md
- docs/governance/local_ai_workstation_micro_blaine_incomplete_prototype_inventory_correction_review_v1.md
- docs/engagement/local_ai_workstation_micro_blaine_incomplete_prototype_inventory_correction_v1.md
- docs/governance/local_ai_workstation_micro_blaine_incomplete_prototype_inventory_correction_claim_boundary_v1.md
- docs/governance/local_ai_workstation_micro_blaine_completion_requirements_review_v1.md
- docs/engagement/local_ai_workstation_micro_blaine_completion_requirements_v1.md
- docs/governance/local_ai_workstation_micro_blaine_completion_requirements_claim_boundary_v1.md

## 3. Focus Decision

Decision: SIX-BUILD STANDARD ARCHITECTURE REQUIREMENTS RECORDED WITH BOUNDARY CONDITIONS

The owner-owned partial micro blAIne path is documented but not the focus of this batch.

The current design focus returns to the six formal blAIne builds.

This artifact defines architecture requirement posture across the six builds.

This artifact does not select exact parts.

This artifact does not create pricing.

This artifact does not create a shopping list or bill of materials.

This artifact does not authorize procurement.

This artifact does not authorize hardware sales.

This artifact does not authorize the Build Offering.

## 4. Six-Build Design Scope

The design scope covers:

- micro blAIne: single RTX 3090
- mini blAIne: dual RTX 3090
- prime blAIne: single RTX 4090
- pro blAIne: dual RTX 4090
- core blAIne: single RTX 5090
- blAIne: dual RTX 5090

The scope addresses GPU anchor, CPU, motherboard/platform, memory, storage, PSU, cooling, enclosure, airflow, networking, cabling/accessories, runtime, validation, workload modifiers, and bounded configurability.

## 5. What This Batch Clarifies

This batch clarifies:

- architecture progression across all six classes
- differences between single-GPU and dual-GPU platform requirements
- class-specific role and workload emphasis
- when platform, power, cooling, memory, storage, networking, runtime, and validation posture should escalate
- how media workloads modify supporting architecture
- what may vary within each class without replacing its identity
- what later candidate parts manifests must resolve

The classes are role-fit positions, not a good / better / best ladder.

## 6. Relationship To Standard Parts Philosophy

The standard parts philosophy supplies the selection principles for future exact candidates.

Standard parts should be selected because they satisfy workstation requirements, not because they are already owned.

The six-build architecture supplies the class-specific requirements those future candidates must satisfy.

## 7. Relationship To Parts Requirement Matrix

The parts requirement matrix maps common component categories across the six classes.

This artifact develops that mapping into standard architecture posture, cross-class comparisons, and escalation rules.

Neither artifact selects exact parts or establishes compatibility.

## 8. Relationship To Owner-Owned Partial Inventory Path

The owner-owned micro blAIne inventory path remains incomplete and parked for now.

It is not the baseline for the official standard line.

No owner-owned item is adopted, rejected, validated, or standardized by this batch.

Future work on that path remains governed by its correction, completion, validation, and disposition boundaries.

## 9. Relationship To Future Candidate Parts Manifests

Future exact candidate parts manifests require separate authorization.

If authorized, manifests must translate these architecture postures into exact candidates while recording compatibility, substitutions, supply risk, thermal/power risk, noise/space risk, runtime posture, validation needs, and all commercial boundaries.

An exact candidate is not approved merely because it matches a category label.

## 10. Relationship To Build Offering

The Build Offering composition model remains internal planning for a separate candidate track.

The six-build architecture may inform a future Build Offering only if that offering is separately reviewed and authorized.

Build Offering remains unauthorized, not public-ready, not inquiry-active, not pricing-authorized, not sales-authorized, and not delivery-authorized.

## 11. Non-Authorization Statement

This review is not exact parts selection, a bill of materials, shopping list, pricing, purchase recommendation, procurement plan, hardware sales language, or Build Offering authorization.

It does not authorize paid use, booking, quotes, proposals, contracts, hardware purchasing, delivery, installation, setup, software setup, driver setup, remote administration, managed IT, support obligations, warranty or repair responsibility, guarantees, public proof, testimonials, case studies, or production deployment.

It does not validate owner-owned parts or any future build.

## 12. Next Recommended Work

The next recommended work is a six-class candidate-selection authorization review.

That review should decide whether exact candidate parts research may begin, whether all six classes should proceed together or in controlled groups, and what evidence and revision rules candidate manifests must use.

No exact parts research, pricing, procurement, sales, or Build Offering activation is authorized by this recommendation.
