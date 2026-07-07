# Local AI Workstation Hardware Architecture Claim Boundary v1

Status: Hardware architecture claim boundary artifact.

Current governing catalog: docs/services/professional_services_catalog_v22.md

Current remote checkpoint: ac2f0c09d7895860647d69d3a88cf6c41e2259db

## Purpose

This boundary defines how hardware architecture requirements for the formal blAIne local AI workstation build classes may and may not be used.

This boundary exists so hardware architecture requirements do not become exact parts selection, parts manifests, benchmark claims, guaranteed capability claims, guaranteed model support claims, production suitability claims, client outcome claims, public proof claims, testimonials, case studies, sales offers, Build Offering authorization, delivery authorization, paid-use authorization, pricing authorization, procurement authority, hardware purchasing authority, hardware sales authority, installation authority, setup authority, warranty responsibility, repair responsibility, managed IT authority, or production deployment approval.

## Source Artifacts

- docs/services/professional_services_catalog_v22.md
- docs/governance/local_ai_workstation_build_class_workload_assumptions_review_v1.md
- docs/engagement/local_ai_workstation_blAIne_build_class_workload_assumptions_v1.md
- docs/governance/local_ai_workstation_workload_assumption_claim_boundary_v1.md
- docs/governance/local_ai_workstation_role_fit_build_class_profiles_review_v1.md
- docs/governance/local_ai_workstation_role_fit_build_class_profiles_record_v1.md
- docs/engagement/local_ai_workstation_blAIne_role_fit_build_class_profiles_v1.md
- docs/governance/local_ai_workstation_role_fit_claim_boundary_v1.md
- docs/engagement/local_ai_workstation_blAIne_hardware_architecture_requirements_v1.md

## Formal Build Classes Covered

- micro blAIne: single RTX 3090
- mini blAIne: dual RTX 3090
- prime blAIne: single RTX 4090
- pro blAIne: dual RTX 4090
- core blAIne: single RTX 5090
- blAIne: dual RTX 5090

## Architecture Categories Covered

This boundary applies to all hardware architecture requirement categories recorded for each class:

- GPU layout expectations
- CPU/platform requirements
- motherboard / PCIe lane requirements
- RAM floor and recommended RAM posture
- NVMe/storage architecture
- PSU requirements
- cooling / airflow requirements
- case/enclosure constraints
- noise/power/thermal limits
- expansion requirements
- Linux/container/local-AI runtime assumptions
- validation boundary
- what must not be claimed yet
- what still requires later parts-manifest review

## Permitted Use

Hardware architecture requirements may be used for internal planning.

Hardware architecture requirements may support future parts-manifest preparation.

Hardware architecture requirements may support future build validation boundary review.

Hardware architecture requirements may support future Build Offering composition-model review.

Hardware architecture requirements may describe architecture-level planning posture for the formal blAIne build classes.

Hardware architecture requirements may distinguish single-GPU and dual-GPU planning architecture.

Hardware architecture requirements may identify validation needs before any future claim, public-readiness review, pricing review, procurement review, delivery review, installation review, setup review, support review, warranty review, repair review, managed IT review, or production deployment review.

## Required Boundary Language

These are architecture requirements only.

Architecture requirements are planning requirements derived from workload assumptions.

Architecture requirements do not select exact parts.

Architecture requirements do not create parts manifests.

Architecture requirements are not benchmark claims.

Architecture requirements are not guaranteed capability claims.

Architecture requirements are not guaranteed model support claims.

Architecture requirements are not production suitability claims.

Architecture requirements are not client outcome claims.

Architecture requirements are not public proof claims.

Architecture requirements are not testimonials or case studies.

Architecture requirements are not sales offers.

Architecture requirements are not delivery authorization.

Architecture requirements are not paid-use authorization.

Architecture requirements are not pricing authorization.

Architecture requirements are not procurement authorization.

Architecture requirements are not hardware purchasing authorization.

Architecture requirements are not hardware sales authorization.

Architecture requirements are not installation authorization.

Architecture requirements are not setup authorization.

Architecture requirements are not warranty or repair responsibility.

Architecture requirements are not production deployment approval.

## Prohibited Claim Types

Architecture requirements are not exact parts selections.

Architecture requirements are not parts manifests.

Architecture requirements are not benchmark claims.

Architecture requirements are not performance claims.

Architecture requirements are not guaranteed capability claims.

Architecture requirements are not guaranteed model support claims.

Architecture requirements are not guaranteed context-length claims.

Architecture requirements are not guaranteed throughput claims.

Architecture requirements are not guaranteed latency claims.

Architecture requirements are not guaranteed fine-tuning claims.

Architecture requirements are not guaranteed RAG quality claims.

Architecture requirements are not guaranteed multi-GPU scaling claims.

Architecture requirements are not guaranteed combined-VRAM claims.

Architecture requirements are not production suitability claims.

Architecture requirements are not client outcome claims.

Architecture requirements are not public proof claims.

Architecture requirements are not testimonials.

Architecture requirements are not case studies.

Architecture requirements are not sales offers.

Architecture requirements are not quote language.

Architecture requirements are not proposal language.

Architecture requirements are not contract language.

Architecture requirements are not pricing language.

Architecture requirements are not purchase language.

Architecture requirements are not procurement terms.

Architecture requirements are not warranty language.

Architecture requirements are not repair terms.

Architecture requirements are not installation terms.

Architecture requirements are not setup terms.

Architecture requirements are not managed IT terms.

## Exact Parts Boundary

Hardware architecture requirements may describe planning floors, architecture posture, capacity classes, layout needs, validation needs, and later review needs.

Hardware architecture requirements must not select exact GPU models.

Hardware architecture requirements must not select exact CPUs.

Hardware architecture requirements must not select exact motherboards.

Hardware architecture requirements must not select exact RAM kits.

Hardware architecture requirements must not select exact NVMe drives.

Hardware architecture requirements must not select exact PSUs.

Hardware architecture requirements must not select exact coolers.

Hardware architecture requirements must not select exact cases.

Hardware architecture requirements must not select exact fans.

Hardware architecture requirements must not select exact networking cards.

Hardware architecture requirements must not select exact cables.

Hardware architecture requirements must not create a bill of materials.

Hardware architecture requirements must not create a purchase list.

## GPU And VRAM Boundary

GPU layout requirements may identify the formal GPU class for each blAIne class.

GPU layout requirements may distinguish single-GPU and dual-GPU planning posture.

GPU layout requirements may state that RTX 3090 and RTX 4090 classes are treated as 24 GB VRAM-class planning assumptions.

GPU layout requirements may treat RTX 5090 classes as next-generation high-end planning assumptions subject to later exact GPU model, VRAM amount, driver, thermal, power, connector, availability, and workload validation.

GPU layout requirements must not guarantee that a model will fit.

GPU layout requirements must not guarantee that a quantization strategy will work.

GPU layout requirements must not guarantee a context length.

GPU layout requirements must not guarantee throughput.

GPU layout requirements must not guarantee latency.

GPU layout requirements must not guarantee fine-tuning support.

GPU layout requirements must not guarantee multimodal support.

GPU layout requirements must not imply that two GPUs automatically combine into one VRAM pool.

GPU layout requirements must not imply production readiness.

## Single-GPU And Dual-GPU Boundary

Single-GPU classes may be described as single-GPU architecture requirements only.

Dual-GPU classes may be described as supporting possible workload separation, service separation, parallel jobs, experimentation, or orchestration planning.

Dual-GPU classes must not be represented as automatically providing combined VRAM for a single model.

Single-model multi-GPU behavior requires later runtime, model, quantization, context, driver, interconnect, framework, thermal, power, and validation review.

## Runtime Boundary

Linux, container, and local-AI runtime assumptions may describe likely validation targets.

Runtime assumptions do not authorize software setup.

Runtime assumptions do not authorize remote administration.

Runtime assumptions do not authorize managed IT.

Runtime assumptions do not authorize production deployment.

Runtime assumptions do not create support obligations.

Runtime assumptions do not guarantee driver, container, runtime, framework, model, or service compatibility.

## Build Offering Boundary

The Local AI Workstation Build Offering remains a separate candidate track.

The Local AI Workstation Build Offering is not yet authorized.

The hardware architecture requirements do not make the Build Offering public-ready.

The hardware architecture requirements do not make the Build Offering publication-active.

The hardware architecture requirements do not make the Build Offering inquiry-active.

The hardware architecture requirements do not make the Build Offering delivery-authorized.

The hardware architecture requirements do not make the Build Offering paid-use authorized.

The hardware architecture requirements do not make the Build Offering pricing-authorized.

The hardware architecture requirements do not make the Build Offering procurement-authorized.

The hardware architecture requirements do not make the Build Offering hardware-purchasing-authorized.

The hardware architecture requirements do not make the Build Offering hardware-sales-authorized.

The hardware architecture requirements do not make the Build Offering installation-authorized.

The hardware architecture requirements do not make the Build Offering setup-authorized.

The hardware architecture requirements do not make the Build Offering software-setup-authorized.

The hardware architecture requirements do not make the Build Offering remote-administration-authorized.

The hardware architecture requirements do not make the Build Offering managed-IT-authorized.

The hardware architecture requirements do not make the Build Offering warranty-authorized.

The hardware architecture requirements do not make the Build Offering repair-authorized.

The hardware architecture requirements do not make the Build Offering production-deployment-authorized.

## Non-Authorization

This boundary does not authorize the Build Offering.

This boundary does not select exact parts.

This boundary does not create parts manifests.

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

This boundary does not authorize installation.

This boundary does not authorize software setup.

This boundary does not authorize remote administration.

This boundary does not authorize managed IT.

This boundary does not authorize delivery.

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

The hardware architecture requirements may be used as internal planning requirements for future parts-manifest preparation and build validation boundary review.

The hardware architecture requirements may not be used as exact parts selections, parts manifests, benchmark claims, guaranteed capability claims, guaranteed model support claims, sales offers, delivery authorization, paid-use authorization, pricing authorization, procurement authorization, hardware sales authorization, installation authorization, setup authorization, managed IT authorization, warranty responsibility, repair responsibility, or production deployment approval.

The Local AI Workstation Build Offering remains unauthorized.
