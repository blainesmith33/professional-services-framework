# Local AI Workstation Candidate Parts-Manifest Structure Review v1

Status: Candidate parts-manifest structure review artifact.

Current governing catalog: docs/services/professional_services_catalog_v22.md

Current remote checkpoint: a03342bcc84c86528ed159c98163fc98f3d10a01

## Purpose

This review evaluates the GPU-first candidate parts-manifest structure for the formal blAIne local AI workstation build classes.

This review records manifest structure only.

This review exists before exact parts are selected.

This review does not create final parts manifests.

This review does not authorize the Local AI Workstation Build Offering.

This review does not authorize procurement, hardware purchasing, hardware sales, delivery, installation, setup, software setup, remote administration, managed IT, paid use, pricing, booking, quotes, proposals, contracts, warranty responsibility, repair responsibility, sales offers, or production deployment approval.

## Sources Reviewed

- docs/services/professional_services_catalog_v22.md
- docs/governance/local_ai_workstation_build_class_workload_assumptions_review_v1.md
- docs/engagement/local_ai_workstation_blAIne_build_class_workload_assumptions_v1.md
- docs/governance/local_ai_workstation_workload_assumption_claim_boundary_v1.md
- docs/governance/local_ai_workstation_hardware_architecture_requirements_review_v1.md
- docs/engagement/local_ai_workstation_blAIne_hardware_architecture_requirements_v1.md
- docs/governance/local_ai_workstation_hardware_architecture_claim_boundary_v1.md

## Generated Batch Artifacts

This review governs the following GPU-first candidate parts-manifest structure batch artifacts:

- docs/engagement/local_ai_workstation_blAIne_candidate_parts_manifest_structure_v1.md
- docs/governance/local_ai_workstation_candidate_parts_manifest_claim_boundary_v1.md

## Review Rationale

The formal build-class lineup records six blAIne product classes.

The role-fit profile batch records the owner-approved interpretation of those classes by role.

The workload assumptions batch records class-specific workload assumptions.

The hardware architecture requirements batch records architecture-level requirements before exact parts selection.

The next required step is a GPU-first candidate parts-manifest structure so future class manifests follow a consistent field order and preserve GPU-first design logic.

The GPU class is the primary architectural anchor for each build.

CPU, motherboard/platform, PCIe layout, RAM posture, storage architecture, PSU, cooling, enclosure, runtime assumptions, validation needs, and expansion posture must be derived from the GPU class and intended workload role.

The GPU must not be treated as just another line item in a generic PC build.

This step should not select exact parts.

This step should not create bills of materials.

This step should not create purchase lists.

This step should not create pricing.

This step should not create procurement terms.

This step should not authorize the Build Offering.

## Formal Build Classes Reviewed

- micro blAIne: single RTX 3090
- mini blAIne: dual RTX 3090
- prime blAIne: single RTX 4090
- pro blAIne: dual RTX 4090
- core blAIne: single RTX 5090
- blAIne: dual RTX 5090

## Role-Fit Map Preserved

- micro blAIne: focused backend / LoRA / RAG / support node
- mini blAIne: main inference / multi-model local AI workstation
- prime blAIne: premium single-GPU developer workstation
- pro blAIne: high-performance dual-GPU AI workstation
- core blAIne: high-end single-GPU command workstation
- blAIne: flagship orchestration / infrastructure node

## GPU-First Manifest Field Order Reviewed

The candidate parts-manifest structure defines these required fields in this order:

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

## Scaffold Coverage

The candidate parts-manifest structure includes blank GPU-first category-only scaffolds for:

- micro blAIne
- mini blAIne
- prime blAIne
- pro blAIne
- core blAIne
- blAIne

Each scaffold places the GPU-first design anchor and GPU category before supporting platform categories.

Each scaffold keeps CPU, motherboard/platform, PCIe layout, RAM, storage, PSU, cooling, enclosure, networking, cabling/accessory, runtime, validation, risk, responsibility, procurement, pricing, warranty/repair, delivery/setup, and claim fields derived from the GPU anchor and role-fit workload.

## OS/Runtime Posture Clarification

This batch records OS/runtime posture as a validation and configuration dimension, not a separate product-class split.

The build classes remain GPU-first hardware classes.

This batch does not create separate Windows and Linux product classes.

Linux-first posture is the default assumption for serious local AI, container-native workflows, server-style workflows, multi-GPU workflows, orchestration workflows, and infrastructure-node workflows.

Windows-compatible posture is valid as a client-preference path for desktop, creator, GUI-heavy, hybrid, or Windows-dependent workflows.

Windows compatibility is a separate validation path.

Windows compatibility must not be represented as identical runtime behavior to Linux-first posture.

OS/runtime posture does not authorize software setup, driver setup, managed IT, remote administration, support obligations, warranty or repair responsibility, or production deployment.

## Review Assessment

The candidate parts-manifest structure is coherent with catalog v22, the committed workload assumptions, and the committed hardware architecture requirements.

The structure preserves the product-line framing that the blAIne workstation line is a family of role-fit local AI compute nodes.

The structure preserves the rule that the product line must not be framed as good / better / best.

The structure preserves the rule that the product line must be framed as role-fit compute nodes.

The structure is GPU-first across all six classes.

The structure does not select exact parts.

The structure does not create final parts manifests.

The structure does not create bills of materials.

The structure does not create purchase lists.

The structure does not name specific manufacturers.

The structure does not name specific retailers.

The structure does not include prices.

The structure does not include purchase links.

The structure does not create benchmark claims.

The structure does not create guaranteed capability claims.

The structure does not create guaranteed model support claims.

The structure does not create production suitability claims.

The structure does not create client outcome claims.

The structure does not create delivery authorization.

The structure does not create paid-use authorization.

The structure does not create pricing authorization.

The structure does not create procurement authorization.

The structure does not create hardware purchasing authorization.

The structure does not create hardware sales authorization.

The structure does not create installation authorization.

The structure does not create setup authorization.

The structure does not create managed IT authorization.

The structure does not create warranty or repair responsibility.

The structure does not create production deployment approval.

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

## Current Boundaries Preserved

Local AI Workstation Planning Review remains PUBLICATION-ACTIVE WITH BOUNDARY CONDITIONS.

Local AI Workstation Planning Review remains LIMITED PUBLIC INQUIRY-ACTIVE WITH BOUNDARY CONDITIONS.

Planning Review remains limited to planning, fit-check, and boundary-screening unless later separately authorized.

Local AI Workstation Build Offering remains a separate candidate track.

Local AI Workstation Build Offering is not yet authorized.

Formal build classes are recorded.

Role-fit profiles are recorded.

Workload assumptions are recorded.

Hardware architecture requirements are recorded.

Candidate parts-manifest structure is recorded.

Build Offering remains unauthorized.

Paid use remains unauthorized.

Pricing remains unauthorized.

Booking remains unauthorized.

Quotes remain unauthorized.

Proposals remain unauthorized.

Contracts remain unauthorized.

Broad outreach remains unauthorized.

Cold outreach remains unauthorized.

LinkedIn outreach remains unauthorized.

Website onboarding remains unauthorized.

Website intake remains unauthorized.

Website implementation remains unauthorized.

Hardware procurement, hardware purchasing, hardware sales, installation, software setup, remote administration, managed IT, guarantees, public proof, testimonials, case studies, warranty responsibility, repair responsibility, and production deployment approval remain unauthorized unless separately reviewed and authorized.

## Non-Authorization

This review does not authorize the Build Offering.

This review does not create final parts manifests.

This review does not select exact parts.

This review does not create bills of materials.

This review does not create purchase lists.

This review does not create pricing.

This review does not create sales copy.

This review does not create purchase language.

This review does not create quote language.

This review does not create proposal language.

This review does not create contract language.

This review does not create warranty language.

This review does not create procurement terms.

This review does not authorize procurement.

This review does not authorize hardware purchasing.

This review does not authorize hardware sales.

This review does not authorize delivery.

This review does not authorize installation.

This review does not authorize setup.

This review does not authorize software setup.

This review does not authorize remote administration.

This review does not authorize managed IT.

This review does not authorize paid use.

This review does not authorize pricing.

This review does not authorize warranty responsibility.

This review does not authorize repair responsibility.

This review does not authorize production deployment approval.

## Review Result

The Local AI Workstation GPU-first candidate parts-manifest structure is ready to be recorded as internal manifest-structure planning.

No Build Offering authorization is created by this review.

No exact parts are selected by this review.

No final parts manifests are created by this review.

No bills of materials are created by this review.

No purchase lists are created by this review.

No procurement, hardware purchasing, hardware sales, delivery, installation, setup, software setup, remote administration, managed IT, paid-use, pricing, booking, quote, proposal, contract, warranty, repair, sales offer, or production deployment authorization is created by this review.
