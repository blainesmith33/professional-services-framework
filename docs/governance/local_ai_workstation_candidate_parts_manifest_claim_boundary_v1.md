# Local AI Workstation Candidate Parts-Manifest Claim Boundary v1

Status: Candidate parts-manifest claim boundary artifact.

Current governing catalog: docs/services/professional_services_catalog_v22.md

Current remote checkpoint: a03342bcc84c86528ed159c98163fc98f3d10a01

## Purpose

This boundary defines how GPU-first candidate parts-manifest structures for the formal blAIne local AI workstation build classes may and may not be used.

This boundary exists so candidate parts-manifest structures do not become exact parts selections, final parts manifests, bills of materials, purchase lists, procurement terms, pricing, sales offers, benchmark claims, guaranteed capability claims, guaranteed model support claims, production suitability claims, client outcome claims, Build Offering authorization, delivery authorization, paid-use authorization, procurement authorization, hardware purchasing authorization, hardware sales authorization, installation authorization, setup authorization, managed IT authorization, warranty responsibility, repair responsibility, or production deployment approval.

## Source Artifacts

- docs/services/professional_services_catalog_v22.md
- docs/governance/local_ai_workstation_build_class_workload_assumptions_review_v1.md
- docs/engagement/local_ai_workstation_blAIne_build_class_workload_assumptions_v1.md
- docs/governance/local_ai_workstation_workload_assumption_claim_boundary_v1.md
- docs/governance/local_ai_workstation_hardware_architecture_requirements_review_v1.md
- docs/engagement/local_ai_workstation_blAIne_hardware_architecture_requirements_v1.md
- docs/governance/local_ai_workstation_hardware_architecture_claim_boundary_v1.md
- docs/engagement/local_ai_workstation_blAIne_candidate_parts_manifest_structure_v1.md

## Formal Build Classes Covered

- micro blAIne: single RTX 3090
- mini blAIne: dual RTX 3090
- prime blAIne: single RTX 4090
- pro blAIne: dual RTX 4090
- core blAIne: single RTX 5090
- blAIne: dual RTX 5090

## GPU-First Structure Boundary

Every formal blAIne build class is GPU-first.

The GPU class is the primary architectural anchor for each build.

CPU, motherboard/platform, PCIe layout, RAM posture, storage architecture, PSU, cooling, enclosure, runtime assumptions, validation needs, and expansion posture must be derived from the GPU class and intended workload role.

The GPU must not be treated as just another line item in a generic PC build.

The manifest structure must preserve GPU-first design logic across all six classes.

## Candidate Manifest Fields Covered

This boundary applies to all required candidate manifest fields:

- build class name
- role-fit identity
- GPU-first design anchor
- GPU category
- intended workload posture
- GPU-driven architecture implications
- CPU category
- motherboard/platform category
- PCIe layout requirements
- RAM category
- storage category
- PSU category
- cooling category
- case/enclosure category
- networking category
- cabling/accessory category
- operating system/runtime posture, including Linux-first default, Windows-compatible validation path, and any later dual-runtime boundary where applicable
- validation notes
- substitute/acceptable alternative handling
- unavailable/retired parts handling
- supply-risk notes
- compatibility-risk notes
- thermal/power-risk notes
- noise/space-risk notes
- client-responsibility notes
- owner-responsibility boundary
- procurement boundary
- pricing boundary
- warranty/repair boundary
- delivery/setup boundary
- claim boundary

## Permitted Use

Candidate parts-manifest structures may be used for internal planning.

Candidate parts-manifest structures may define the required field order for future class manifests.

Candidate parts-manifest structures may provide blank category-only scaffolds for future manifest work.

Candidate parts-manifest structures may preserve GPU-first design logic before exact parts selection.

Candidate parts-manifest structures may support future parts-manifest review.

Candidate parts-manifest structures may support future build validation boundary review.

Candidate parts-manifest structures may support future Build Offering composition-model review.

Candidate parts-manifest structures may identify supply, compatibility, thermal, power, noise, space, client-responsibility, owner-responsibility, procurement, pricing, warranty/repair, delivery/setup, and claim-boundary fields for later review.

## Required Boundary Language

Candidate parts-manifest structures are not exact parts selections.

Candidate parts-manifest structures are not final parts manifests.

Candidate parts-manifest structures are not bills of materials.

Candidate parts-manifest structures are not purchase lists.

Candidate parts-manifest structures are not procurement terms.

Candidate parts-manifest structures are not pricing.

Candidate parts-manifest structures are not sales offers.

Candidate parts-manifest structures are not benchmark claims.

Candidate parts-manifest structures are not guaranteed capability claims.

Candidate parts-manifest structures are not guaranteed model support claims.

Candidate parts-manifest structures are not production suitability claims.

Candidate parts-manifest structures are not client outcome claims.

Candidate parts-manifest structures are not delivery authorization.

Candidate parts-manifest structures are not paid-use authorization.

Candidate parts-manifest structures are not procurement authorization.

Candidate parts-manifest structures are not hardware purchasing authorization.

Candidate parts-manifest structures are not hardware sales authorization.

Candidate parts-manifest structures are not installation authorization.

Candidate parts-manifest structures are not setup authorization.

Candidate parts-manifest structures are not managed IT authorization.

Candidate parts-manifest structures are not warranty or repair responsibility.

Candidate parts-manifest structures are not production deployment approval.

## Prohibited Content

Candidate parts-manifest structures must not name specific manufacturers.

Candidate parts-manifest structures must not name specific CPU models.

Candidate parts-manifest structures must not name specific motherboard models.

Candidate parts-manifest structures must not name specific RAM kits.

Candidate parts-manifest structures must not name specific SSD models.

Candidate parts-manifest structures must not name specific PSU models.

Candidate parts-manifest structures must not name specific cases.

Candidate parts-manifest structures must not name specific coolers.

Candidate parts-manifest structures must not name specific retailers.

Candidate parts-manifest structures must not include prices.

Candidate parts-manifest structures must not include purchase links.

Candidate parts-manifest structures must not create bills of materials.

Candidate parts-manifest structures must not create purchase lists.

Candidate parts-manifest structures must not create procurement terms.

Candidate parts-manifest structures must not create quote language.

Candidate parts-manifest structures must not create proposal language.

Candidate parts-manifest structures must not create contract language.

Candidate parts-manifest structures must not create warranty language.

## GPU Category Boundary

GPU category fields may identify the formal GPU class for each blAIne class.

GPU category fields may distinguish single-GPU and dual-GPU category posture.

GPU category fields may state RTX 3090, RTX 4090, or RTX 5090 class because those are the recorded formal build classes.

GPU category fields must not select exact GPU models.

GPU category fields must not name manufacturers.

GPU category fields must not name sellers.

GPU category fields must not state prices.

GPU category fields must not include purchase links.

GPU category fields must not guarantee model fit, capability, throughput, latency, context length, runtime compatibility, thermal behavior, power behavior, or production suitability.

Dual-GPU category fields must not imply combined VRAM for one model.

## Substitute And Availability Boundary

Substitute and acceptable alternative handling may define review rules only.

Unavailable or retired parts handling may define review rules only.

Supply-risk notes may identify risk categories only.

These fields must not name candidate replacement parts.

These fields must not name sellers.

These fields must not recommend purchases.

These fields must not authorize procurement.

These fields must not authorize hardware purchasing.

These fields must not authorize hardware sales.

## Responsibility Boundary

Client-responsibility notes may identify future questions about environment, power, space, network, data, access, and use-case constraints.

Owner-responsibility boundary fields may identify that owner responsibility remains undefined until later review.

These fields do not create delivery responsibility.

These fields do not create setup responsibility.

These fields do not create software setup responsibility.

These fields do not create remote administration responsibility.

These fields do not create managed IT responsibility.

These fields do not create warranty responsibility.

These fields do not create repair responsibility.

These fields do not create production deployment responsibility.

## OS/Runtime Boundary

OS/runtime posture is a validation and configuration dimension.

OS/runtime posture does not create separate Windows and Linux product classes.

The build classes remain GPU-first hardware classes.

Linux-first posture is the default assumption for serious local AI, container-native workflows, server-style workflows, multi-GPU workflows, orchestration workflows, and infrastructure-node workflows.

Windows-compatible posture is valid as a client-preference path for desktop, creator, GUI-heavy, hybrid, or Windows-dependent workflows.

Windows compatibility is a separate validation path.

Windows-compatible posture is not a guarantee of identical behavior to Linux-first posture.

OS/runtime posture does not authorize software setup.

OS/runtime posture does not authorize driver setup.

OS/runtime posture does not authorize remote administration.

OS/runtime posture does not authorize managed IT.

OS/runtime posture does not authorize support obligations.

OS/runtime posture does not authorize warranty or repair responsibility.

OS/runtime posture does not authorize production deployment.

## Build Offering Boundary

The Local AI Workstation Build Offering remains a separate candidate track.

The Local AI Workstation Build Offering is not yet authorized.

The candidate parts-manifest structure does not make the Build Offering public-ready.

The candidate parts-manifest structure does not make the Build Offering publication-active.

The candidate parts-manifest structure does not make the Build Offering inquiry-active.

The candidate parts-manifest structure does not make the Build Offering delivery-authorized.

The candidate parts-manifest structure does not make the Build Offering paid-use authorized.

The candidate parts-manifest structure does not make the Build Offering pricing-authorized.

The candidate parts-manifest structure does not make the Build Offering procurement-authorized.

The candidate parts-manifest structure does not make the Build Offering hardware-purchasing-authorized.

The candidate parts-manifest structure does not make the Build Offering hardware-sales-authorized.

The candidate parts-manifest structure does not make the Build Offering installation-authorized.

The candidate parts-manifest structure does not make the Build Offering setup-authorized.

The candidate parts-manifest structure does not make the Build Offering software-setup-authorized.

The candidate parts-manifest structure does not make the Build Offering remote-administration-authorized.

The candidate parts-manifest structure does not make the Build Offering managed-IT-authorized.

The candidate parts-manifest structure does not make the Build Offering warranty-authorized.

The candidate parts-manifest structure does not make the Build Offering repair-authorized.

The candidate parts-manifest structure does not make the Build Offering production-deployment-authorized.

## Non-Authorization

This boundary does not authorize the Build Offering.

This boundary does not create final parts manifests.

This boundary does not select exact parts.

This boundary does not create bills of materials.

This boundary does not create purchase lists.

This boundary does not create pricing.

This boundary does not create sales copy.

This boundary does not create purchase language.

This boundary does not create quote language.

This boundary does not create proposal language.

This boundary does not create contract language.

This boundary does not create warranty language.

This boundary does not create procurement terms.

This boundary does not authorize procurement.

This boundary does not authorize hardware purchasing.

This boundary does not authorize hardware sales.

This boundary does not authorize delivery.

This boundary does not authorize installation.

This boundary does not authorize setup.

This boundary does not authorize software setup.

This boundary does not authorize remote administration.

This boundary does not authorize managed IT.

This boundary does not authorize paid use.

This boundary does not authorize pricing.

This boundary does not authorize warranty responsibility.

This boundary does not authorize repair responsibility.

This boundary does not authorize production deployment approval.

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

## Boundary Result

The GPU-first candidate parts-manifest structure may be used as an internal structure for future class manifest review.

The GPU-first candidate parts-manifest structure may not be used as exact parts selections, final parts manifests, bills of materials, purchase lists, procurement terms, pricing, sales offers, benchmark claims, guaranteed capability claims, guaranteed model support claims, production suitability claims, client outcome claims, delivery authorization, paid-use authorization, procurement authorization, hardware purchasing authorization, hardware sales authorization, installation authorization, setup authorization, managed IT authorization, warranty responsibility, repair responsibility, or production deployment approval.

The Local AI Workstation Build Offering remains unauthorized.
