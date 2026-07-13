# Local AI Workstation micro blAIne Phase 2 Thermal, Mechanical, and Power Candidate Research v1

## 1. Purpose

This artifact records Phase 2 thermal, mechanical, airflow, GPU-support, PSU-native power-cabling, fan-control, thermal-interface, and serviceability candidate research for the formal standard micro blAIne class.

It tests the committed Phase 1 platform candidates and provisional architecture paths against integration requirements. It names actual Phase 2 candidates only inside the candidate-only and non-commercial research boundary.

## 2. Status

Internal candidate-research artifact.

Phase 2 thermal, mechanical, and power integration research.

No direct micro blAIne validation was performed.

## 3. Research Date

Research date: 2026-07-13.

Access date for external technical sources: 2026-07-13.

## 4. Governing Artifacts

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

No governing conflict was identified that blocks Phase 2.

## 5. Formal micro blAIne Definition

- class: micro blAIne
- GPU anchor: one RTX 3090
- role fit: focused backend / LoRA / RAG / support node
- architecture path: formal single-GPU blAIne class
- runtime posture: Linux-first
- Windows-compatible posture: separately evaluated client-preference path
- design posture: GPU-first, role-fit, bounded-configurable
- product relationship: formal blAIne design, not a generic custom PC
- hierarchy relationship: not an entry-level product and not the bottom of a good / better / best ladder

The formal standard micro blAIne path remains separate from the owner-owned partial prototype inventory. Ownership creates no candidate preference.

## 6. Phase 1 Candidate Context

Phase 1 CPU candidates:

- CPU-01 AMD Ryzen 9 7900
- CPU-02 AMD Ryzen 9 7900X
- CPU-03 AMD Ryzen 7 9700X

Phase 1 motherboard candidates:

- MB-01 ASRock Rack B650D4U-2L2T/BCM
- MB-02 ASUS ProArt X870E-CREATOR WIFI
- MB-03 ASUS PRIME X670E-PRO WIFI

Phase 1 chassis candidates:

- CH-01 Fractal Design Meshify 2 Black Solid
- CH-02 Corsair 5000D AIRFLOW Black
- CH-03 Fractal Design Torrent Black Solid

Phase 1 PSU candidates:

- PSU-01 Seasonic VERTEX GX-1000 ATX 3.1
- PSU-02 be quiet! Straight Power 12 1200W BN517

Phase 1 representative RTX 3090 implementation examples:

- NVIDIA GeForce RTX 3090 Founders Edition
- ASUS ROG Strix GeForce RTX 3090 OC Edition 24GB, model ROG-STRIX-RTX3090-O24G-GAMING

These remain research anchors and provisional candidates, not approved parts.

## 7. Research Method

Research used current external technical sources. Manufacturer specifications, official manuals or support pages, product pages with technical specifications, official cable tables, and official GPU documentation were prioritized for exact model identity and documented specifications.

Independent exact-model measured thermal, acoustic, fan, airflow, or PSU behavior was sought where material. No independent exact-configuration micro blAIne testing exists in this artifact. Where exact-model independent testing was not captured, measured-performance claims are not made and criterion evidence confidence is reduced.

Retailer descriptions, marketplace listings, affiliate pages, search snippets, AI-generated summaries, user ratings, and generic brand reputation were not used as authoritative technical evidence.

## 8. Source Hierarchy

Tier 1 sources are authoritative primary technical sources: manufacturer specifications, official manuals, official support pages, official cable tables, official GPU specifications, and relevant standards-oriented documentation.

Tier 2 sources are high-quality independent technical validation: controlled exact-model thermal testing, acoustic testing, fan testing, PSU electrical testing, or case airflow testing.

Tier 3 sources may identify risk questions but are not used as the sole basis for PASS gate outcomes or high-confidence compatibility claims.

This artifact primarily uses Tier 1 exact-model documentation. Exact-model measured behavior is either not claimed or remains lower confidence.

## 9. Evidence-Confidence Method

HIGH means the criterion is supported by authoritative documentation plus exact-model controlled validation or direct controlled testing relevant to the intended configuration.

MODERATE means the criterion is supported by authoritative exact-model documentation or multiple credible sources but is not directly validated in micro blAIne.

LOW means evidence is incomplete, indirect, revision-uncertain, or materially dependent on later configuration choices.

UNKNOWN means the evidence is insufficient to make a supportable claim.

No criterion in this artifact uses raw score 5. Manufacturer specifications and nominal fit are not treated as HIGH measured micro blAIne validation.

## 10. Candidate-Status Method

Candidate status remains separate from score and evidence confidence.

Candidate statuses used here include:

- ELIGIBLE CANDIDATE
- CONDITIONAL CANDIDATE
- RESEARCH GAP
- VALIDATION REQUIRED
- REJECTED, only for excluded practices or decisive conflicts

If an applicable mandatory gate is UNKNOWN, the controlling status is CONDITIONAL CANDIDATE, RESEARCH GAP, VALIDATION REQUIRED, or REJECTED.

## 11. Phase 2 Mandatory-Gate Interpretation

Gate key:

- G1 GPU-class compatibility
- G2 form-factor and physical-fit compatibility
- G3 required PCIe generation, slot, lane, and bifurcation compatibility
- G4 dual-GPU spacing and topology compatibility where applicable
- G5 electrical compatibility
- G6 PSU capacity and connector compatibility
- G7 thermal and airflow viability
- G8 memory compatibility and capacity posture
- G9 storage and expansion compatibility
- G10 Linux-first compatibility
- G11 required Windows-compatible path feasibility where applicable
- G12 workload-role suitability
- G13 serviceability and assembly feasibility
- G14 safety and standards acceptability
- G15 evidence sufficiency
- G16 no known class-identity conflict
- G17 no known dependency on unsupported assumptions

Gate result values are only PASS, FAIL, UNKNOWN, or NOT APPLICABLE. Conditionality belongs in rationale, unresolved conditions, candidate status, and validation requirements.

## 12. CPU-Cooling Candidate Research

### CC-01 - Noctua NH-U12A chromax.black

Candidate identifier: CC-01. Manufacturer: Noctua. Exact model: NH-U12A chromax.black. Hardware revision: current Noctua product documentation reviewed; exact production revision not selected. Component category: CPU cooling. Applicable provisional paths: Path A, Path B, Path C as a serviceable air-cooling candidate.

Key official specifications: AM5 socket compatibility, 158 mm total height, dual 120 x 25 mm NF-A12x25 PWM chromax.black fans, 0-2000 rpm speed range, 102.1 m3/h maximum airflow, 2.34 mm H2O maximum static pressure, 4-pin fan connector, seven 6 mm heatpipes, soldered fin interface, included NT-H1 thermal compound, SecuFirm2 mounting kit, and six-year manufacturer warranty. Sources: S-P2-01.

Mandatory-gate results: G1 PASS; G2 PASS; G3 NOT APPLICABLE; G4 NOT APPLICABLE; G5 PASS; G6 NOT APPLICABLE; G7 PASS; G8 UNKNOWN; G9 PASS; G10 PASS; G11 PASS; G12 PASS; G13 PASS; G14 PASS; G15 PASS; G16 PASS; G17 PASS.

Gate rationale: The cooler preserves the RTX 3090 class identity and fits all Phase 1 chassis height limits at nominal documentation level. G8 is UNKNOWN because future memory module height and DIMM access are Phase 3 dependencies, even though the narrower cooler posture reduces risk versus large dual-tower coolers. Documentation does not equal direct thermal or acoustic validation.

| Criterion | Weight | Raw score | Weighted points | Criterion rationale | Evidence source IDs | Criterion evidence confidence |
| --------- | -----: | --------: | --------------: | ------------------- | ------------------- | ----------------------------- |
| Role-fit and architecture alignment | 20 | 4 | 16.0 | Serviceable air cooling aligns with the micro support-node role and avoids pump dependence; no direct workload validation exists. | S-P2-01 | MODERATE |
| Stability and reliability posture | 15 | 4 | 12.0 | Air-cooler failure modes are mostly fan-related and the official warranty/support posture is documented. | S-P2-01 | MODERATE |
| Linux-first compatibility | 12 | 3 | 7.2 | Standard PWM fans are OS-independent, but motherboard fan-control behavior under Linux remains platform validation. | S-P2-01 | MODERATE |
| Thermal and acoustic suitability | 10 | 3 | 6.0 | Official specifications support plausibility for CPU-01 and CPU-03; exact sustained CPU/GPU thermals are untested. | S-P2-01 | LOW to MODERATE |
| Electrical and power-delivery suitability | 10 | 4 | 8.0 | 4-pin PWM fan control and modest fan power are straightforward; header loading must still be checked. | S-P2-01 | MODERATE |
| Physical integration and serviceability | 8 | 4 | 6.4 | 158 mm height and 125 mm width support service access better than larger dual towers; exact RAM and socket access remain later checks. | S-P2-01 | MODERATE |
| Expansion and bounded-configurability support | 7 | 3 | 4.2 | Good fit for a bounded single-GPU platform; future memory and M.2 access still constrain layout. | S-P2-01 | MODERATE |
| Validation burden and evidence quality | 6 | 3 | 3.6 | Exact official specs are available, but exact-model independent micro blAIne testing was not captured. | S-P2-01 | MODERATE |
| Lifecycle, firmware, and support posture | 5 | 4 | 4.0 | Current Noctua documentation and warranty posture are clear; no firmware applies. | S-P2-01 | MODERATE |
| Supply continuity and replacement posture | 4 | 3 | 2.4 | Official product documentation supports replacement-path research; supply is not procurement authorization. | S-P2-01 | MODERATE |
| Windows-compatible workflow feasibility | 3 | 3 | 1.8 | OS behavior is weakly applicable because the cooler uses standard PWM fans; Windows behavior is not validated. | S-P2-01 | MODERATE |

Total weighted score: 71.6 / 100.

Overall evidence confidence: MODERATE for specifications; LOW to MODERATE for exact thermal/acoustic behavior. Validation-status distinction: documentation review completed; direct micro blAIne thermal, acoustic, service, and load validation not performed. Candidate status: CONDITIONAL CANDIDATE; VALIDATION REQUIRED because memory-height effects remain UNKNOWN. Source summary: Noctua official product specifications. Known strengths: air-cooling-first serviceability, lower height, narrower tower, standard PWM, included paste. Known tradeoffs: lower cooling headroom than large dual-tower options; CPU-02 170 W default TDP remains a higher validation burden. Known conflicts: no decisive conflict. Unresolved questions: RAM height, motherboard heatsink clearance, sustained combined CPU/GPU behavior, exact fan curve, access to DIMM and M.2 locations. Cross-component dependencies: Phase 1 CPU, motherboard, chassis airflow, memory, RTX 3090 heat, fan control. Required validation: CONFIGURATION REVIEW REQUIRED; THERMAL VALIDATION REQUIRED; ACOUSTIC VALIDATION REQUIRED; LOAD/STABILITY VALIDATION REQUIRED; LINUX VALIDATION REQUIRED. Research date: 2026-07-13. Rubric version: Local AI Workstation blAIne Candidate Parts Selection Rubric v1. Candidate-only boundary statement: internal candidate research only; not final selection, not a bill of materials, not a purchase recommendation, and not Build Offering activation.

### CC-02 - Noctua NH-D15 G2 LBC

Candidate identifier: CC-02. Manufacturer: Noctua. Exact model: NH-D15 G2 LBC. Hardware revision: LBC low-base-convexity variant; current Noctua product documentation reviewed. Component category: CPU cooling. Applicable provisional paths: Path A, Path B, Path C where high-end air-cooling headroom is justified and memory/slot clearance is resolved.

Key official specifications: AM5 socket compatibility, LBC variant optimized by Noctua for relatively flat CPUs such as AM5/AM4, 168 mm total height, two 140 x 25 mm round NF-A14x25r G2 PWM fans, 0-1500 rpm speed range, 155.6 m3/h maximum airflow, 2.56 mm H2O maximum static pressure, 4-pin fan connector, eight heatpipes, soldered fin interface, NT-H2 thermal compound, NA-TPG1 AM5 thermal paste guard, NA-CW1 wipe, SecuFirm2+ mounting system, and six-year warranty. Sources: S-P2-02.

Mandatory-gate results: G1 PASS; G2 UNKNOWN; G3 NOT APPLICABLE; G4 NOT APPLICABLE; G5 PASS; G6 NOT APPLICABLE; G7 PASS; G8 UNKNOWN; G9 PASS; G10 PASS; G11 PASS; G12 PASS; G13 UNKNOWN; G14 PASS; G15 PASS; G16 PASS; G17 PASS.

Gate rationale: The cooler has strong documented air-cooling capacity and nominal chassis-height fit in all Phase 1 chassis, but 168 mm height is close to CH-02's 170 mm limit and the large dual-tower body creates unresolved RAM-height, first-slot, heatsink, fan-lift, and service-access conditions. UNKNOWN is preserved for those fit and service gates.

| Criterion | Weight | Raw score | Weighted points | Criterion rationale | Evidence source IDs | Criterion evidence confidence |
| --------- | -----: | --------: | --------------: | ------------------- | ------------------- | ----------------------------- |
| Role-fit and architecture alignment | 20 | 4 | 16.0 | High-end air cooling preserves serviceability better than AIO dependency and may cover higher CPU thermal burden. | S-P2-02 | MODERATE |
| Stability and reliability posture | 15 | 4 | 12.0 | Air-cooler reliability posture is favorable and official warranty is documented; fit stress remains unresolved. | S-P2-02 | MODERATE |
| Linux-first compatibility | 12 | 3 | 7.2 | Standard PWM fans avoid proprietary software dependence; exact Linux fan-control behavior remains motherboard-dependent. | S-P2-02 | MODERATE |
| Thermal and acoustic suitability | 10 | 4 | 8.0 | Official cooler specifications and large heatpipe/fan design support stronger thermal posture; no exact micro blAIne measurement exists. | S-P2-02 | MODERATE |
| Electrical and power-delivery suitability | 10 | 4 | 8.0 | Two standard PWM fans are electrically simple; header loading and splitter use require configuration review. | S-P2-02 | MODERATE |
| Physical integration and serviceability | 8 | 3 | 4.8 | Large dual tower and 168 mm height create RAM, side-panel, and removal-order risks despite nominal chassis height. | S-P2-02 | LOW to MODERATE |
| Expansion and bounded-configurability support | 7 | 3 | 4.2 | Strong CPU cooling may preserve CPU options but can reduce service room around DIMMs and top PCIe area. | S-P2-02 | MODERATE |
| Validation burden and evidence quality | 6 | 3 | 3.6 | Official details are good; exact RAM, board, chassis, and acoustic evidence is incomplete. | S-P2-02 | MODERATE |
| Lifecycle, firmware, and support posture | 5 | 4 | 4.0 | Current product documentation and mounting support are documented; no firmware applies. | S-P2-02 | MODERATE |
| Supply continuity and replacement posture | 4 | 3 | 2.4 | Current official product posture supports replacement research; exact revision must be checked later. | S-P2-02 | MODERATE |
| Windows-compatible workflow feasibility | 3 | 3 | 1.8 | Standard PWM cooling is weakly OS-dependent; Windows behavior is not validated. | S-P2-02 | MODERATE |

Total weighted score: 72.0 / 100.

Overall evidence confidence: MODERATE for official specifications; LOW to MODERATE for exact fit/service implications. Validation-status distinction: documentation review completed; direct micro blAIne validation not performed. Candidate status: CONDITIONAL CANDIDATE; VALIDATION REQUIRED. Source summary: Noctua official product specifications. Known strengths: large air-cooling headroom posture in this batch, AM5-oriented LBC variant, included NT-H2 and AM5 paste guard. Known tradeoffs: large physical envelope, RAM and side-panel risk, greater service complexity. Known conflicts: no decisive conflict, but CH-02 height margin is narrow. Unresolved questions: DIMM height, PCIe slot proximity, fan lift, motherboard heatsink interference, side-panel closure, service removal with RTX 3090 installed. Cross-component dependencies: exact memory, motherboard, chassis, GPU, airflow, fan header. Required validation: DOCUMENTATION REVIEW REQUIRED; CONFIGURATION REVIEW REQUIRED; THERMAL VALIDATION REQUIRED; ACOUSTIC VALIDATION REQUIRED; LOAD/STABILITY VALIDATION REQUIRED; LINUX VALIDATION REQUIRED. Research date: 2026-07-13. Rubric version: Local AI Workstation blAIne Candidate Parts Selection Rubric v1. Candidate-only boundary statement: internal candidate research only; not final selection, not a purchase recommendation, and not Build Offering activation.

### CC-03 - be quiet! Dark Rock Pro 5

Candidate identifier: CC-03. Manufacturer: be quiet!. Exact model: Dark Rock Pro 5, article number BK036. Hardware revision: current product documentation reviewed; exact production revision not selected. Component category: CPU cooling. Applicable provisional paths: Path A, Path B, Path C where black dual-tower air cooling is acceptable and RAM/service constraints are resolved.

Key official specifications: AMD AM5 / AM4 socket compatibility, 145 x 136 x 168 mm overall dimensions without mounting material, 270 W manufacturer TDP rating, two fans, Silent Wings fan set, 4-pin PWM connector, speed switch with Quiet and Performance modes, 7 heatpipes, 120 x 25 mm and 135 x 25 mm fan dimensions, 12 V fans, safety current 0.20 A / 0.28 A, included thermal grease, Intel and AMD mounting set, screwdriver, CE/UKCA/UL/TUV approvals, and three-year warranty. Sources: S-P2-03.

Mandatory-gate results: G1 PASS; G2 UNKNOWN; G3 NOT APPLICABLE; G4 NOT APPLICABLE; G5 PASS; G6 NOT APPLICABLE; G7 PASS; G8 UNKNOWN; G9 PASS; G10 PASS; G11 PASS; G12 PASS; G13 UNKNOWN; G14 PASS; G15 PASS; G16 PASS; G17 PASS.

Gate rationale: The cooler is AM5-compatible and has substantial official cooling specifications, but its 168 mm height, dual-tower mass, adjustable front fan, and RAM/VRM clearance claims require exact board, memory, and chassis review. Liquid-metal compatibility is not used as a recommendation in this phase.

| Criterion | Weight | Raw score | Weighted points | Criterion rationale | Evidence source IDs | Criterion evidence confidence |
| --------- | -----: | --------: | --------------: | ------------------- | ------------------- | ----------------------------- |
| Role-fit and architecture alignment | 20 | 4 | 16.0 | Dual-tower air cooling fits the air-cooling-first posture when higher CPU cooling margin is needed. | S-P2-03 | MODERATE |
| Stability and reliability posture | 15 | 4 | 12.0 | Air cooling avoids pump/leak modes and official fan/bearing/support specs are documented. | S-P2-03 | MODERATE |
| Linux-first compatibility | 12 | 3 | 7.2 | Standard PWM control avoids Windows-only software; fan behavior under Linux depends on motherboard control. | S-P2-03 | MODERATE |
| Thermal and acoustic suitability | 10 | 4 | 8.0 | Official TDP, fan, and noise specifications support plausibility, but they are not measured micro blAIne acoustics. | S-P2-03 | MODERATE |
| Electrical and power-delivery suitability | 10 | 4 | 8.0 | 4-pin PWM and documented fan currents support header planning; final fan header loading must be checked. | S-P2-03 | MODERATE |
| Physical integration and serviceability | 8 | 3 | 4.8 | Large 168 mm cooler may fit nominally but can complicate DIMM, M.2, and GPU-adjacent service. | S-P2-03 | LOW to MODERATE |
| Expansion and bounded-configurability support | 7 | 3 | 4.2 | Supports CPU headroom but may constrain future memory choice and service order. | S-P2-03 | MODERATE |
| Validation burden and evidence quality | 6 | 3 | 3.6 | Official specs are strong; exact-model independent test evidence was not used as direct micro validation. | S-P2-03 | MODERATE |
| Lifecycle, firmware, and support posture | 5 | 4 | 4.0 | Current product documentation, manuals, and warranty posture are present; no firmware applies. | S-P2-03 | MODERATE |
| Supply continuity and replacement posture | 4 | 3 | 2.4 | Official model documentation supports replacement research; supply is not purchasing guidance. | S-P2-03 | MODERATE |
| Windows-compatible workflow feasibility | 3 | 3 | 1.8 | Cooling hardware is weakly OS-specific; Windows behavior remains separate and unvalidated. | S-P2-03 | MODERATE |

Total weighted score: 72.0 / 100.

Overall evidence confidence: MODERATE for official specifications; LOW to MODERATE for exact mechanical integration. Validation-status distinction: documentation review completed; direct micro blAIne validation not performed. Candidate status: CONDITIONAL CANDIDATE; VALIDATION REQUIRED. Source summary: be quiet! official product page and technical data. Known strengths: high official cooling rating, dual-mode fan behavior, included paste and mounting hardware, air-cooling service posture. Known tradeoffs: large size, 168 mm height, limited warranty compared with Noctua candidates, and potentially more service complexity. Known conflicts: no decisive conflict, but exact RAM and CH-02 side-panel margin remain unresolved. Unresolved questions: DIMM height, fan lift, VRM heatsink clearance, motherboard header access, side-panel closure, exact acoustic behavior. Cross-component dependencies: future memory, motherboard layout, chassis, RTX 3090 heat, fan headers. Required validation: CONFIGURATION REVIEW REQUIRED; THERMAL VALIDATION REQUIRED; ACOUSTIC VALIDATION REQUIRED; LOAD/STABILITY VALIDATION REQUIRED; LINUX VALIDATION REQUIRED. Research date: 2026-07-13. Rubric version: Local AI Workstation blAIne Candidate Parts Selection Rubric v1. Candidate-only boundary statement: internal candidate research only; not final selection, not a purchase recommendation, and not Build Offering activation.

## 13. Chassis-Fan And Airflow Candidate Research

### AF-01 - Fractal Torrent Standard Integrated Airflow Package

Candidate identifier: AF-01. Manufacturer: Fractal Design. Exact model: Torrent Black Solid standard included airflow package: 2x Dynamic X2 GP-18 front fans and 3x Dynamic X2 GP-14 PWM bottom fans as shipped with CH-03. Hardware revision: exact fan production revisions not selected. Component category: chassis fans and integrated airflow components. Applicable provisional path: Path C.

Key official specifications: CH-03 standard package includes 2x Dynamic X2 GP-18 front fans, 3x Dynamic X2 GP-14 PWM bottom fans, front and bottom dust filters, seven total 120/140 mm or four 180 mm fan mounts, bottom fan bracket, 423 mm GPU clearance with front fans mounted, and included GPU support bracket. Sources: S-P2-06.

Mandatory-gate results: G1 PASS; G2 PASS; G3 NOT APPLICABLE; G4 NOT APPLICABLE; G5 PASS; G6 NOT APPLICABLE; G7 PASS; G8 NOT APPLICABLE; G9 PASS; G10 PASS; G11 PASS; G12 PASS; G13 PASS; G14 PASS; G15 PASS; G16 PASS; G17 PASS.

Gate rationale: This is an integrated chassis airflow path rather than a loose fan replacement. It is documentation-level compatible with Path C and directly supports RTX 3090 intake emphasis, but included fan count is not proof of completed thermal or acoustic validation.

| Criterion | Weight | Raw score | Weighted points | Criterion rationale | Evidence source IDs | Criterion evidence confidence |
| --------- | -----: | --------: | --------------: | ------------------- | ------------------- | ----------------------------- |
| Role-fit and architecture alignment | 20 | 4 | 16.0 | Direct front/bottom airflow aligns with sustained RTX 3090 support-node operation. | S-P2-06 | MODERATE |
| Stability and reliability posture | 15 | 4 | 12.0 | Integrated fans, filters, and bracketed access support maintainability; long-run behavior is untested here. | S-P2-06 | MODERATE |
| Linux-first compatibility | 12 | 3 | 7.2 | Fans are hardware-level components, but motherboard PWM/DC behavior under Linux remains validation-dependent. | S-P2-06 | MODERATE |
| Thermal and acoustic suitability | 10 | 4 | 8.0 | Airflow layout is favorable by design documentation; no exact micro blAIne thermal/acoustic testing is performed. | S-P2-06 | MODERATE |
| Electrical and power-delivery suitability | 10 | 3 | 6.0 | Multiple fans require header or hub planning; current draw and control grouping must be reviewed. | S-P2-06 | LOW to MODERATE |
| Physical integration and serviceability | 8 | 4 | 6.4 | Included chassis fit avoids third-party fit questions, but bottom fan service with GPU installed must be checked. | S-P2-06 | MODERATE |
| Expansion and bounded-configurability support | 7 | 3 | 4.2 | Strong for the airflow-sensitive path; less transferable to CH-01 or CH-02. | S-P2-06 | MODERATE |
| Validation burden and evidence quality | 6 | 3 | 3.6 | Exact official package documentation exists; direct load/acoustic testing is absent. | S-P2-06 | MODERATE |
| Lifecycle, firmware, and support posture | 5 | 3 | 3.0 | Chassis fans have no firmware; official package and warranty posture are documented. | S-P2-06 | MODERATE |
| Supply continuity and replacement posture | 4 | 3 | 2.4 | Integrated fan identity supports replacement research, but exact replacement continuity must be checked later. | S-P2-06 | MODERATE |
| Windows-compatible workflow feasibility | 3 | 3 | 1.8 | OS criterion is weakly applicable; fan control remains motherboard-dependent. | S-P2-06 | MODERATE |

Total weighted score: 70.6 / 100.

Overall evidence confidence: MODERATE for official package facts; LOW to MODERATE for measured behavior. Validation-status distinction: documentation review completed; direct micro blAIne thermal and acoustic validation not performed. Candidate status: ELIGIBLE CANDIDATE; VALIDATION REQUIRED. Source summary: Fractal official Torrent technical specifications. Known strengths: direct large-volume airflow, included fans, filters, included GPU support bracket. Known tradeoffs: tied to Path C and top-PSU chassis layout; fan control and service access need validation. Known conflicts: none decisive. Unresolved questions: actual fan curve, motherboard header loading, GPU memory temperature under load, filter restriction, acoustic behavior. Cross-component dependencies: CH-03, MB-02/MB-03, PSU cables, RTX 3090 support and intake path. Required validation: CONFIGURATION REVIEW REQUIRED; THERMAL VALIDATION REQUIRED; ACOUSTIC VALIDATION REQUIRED; LOAD/STABILITY VALIDATION REQUIRED; LINUX VALIDATION REQUIRED. Research date: 2026-07-13. Rubric version: Local AI Workstation blAIne Candidate Parts Selection Rubric v1. Candidate-only boundary statement: internal candidate research only; not final selection, not a purchase recommendation, and not Build Offering activation.

### AF-02 - Noctua NF-A14x25 G2 PWM

Candidate identifier: AF-02. Manufacturer: Noctua. Exact model: NF-A14x25 G2 PWM. Hardware revision: current Noctua product documentation reviewed. Component category: chassis fan / airflow component. Applicable provisional paths: Path A, Path B, and Path C as 140 mm fan supplementation or replacement where the chassis mount supports 140 mm fans.

Key official specifications: 140 x 140 x 25 mm square frame, 0-1500 rpm, 155.6 m3/h maximum airflow, 2.56 mm H2O maximum static pressure, 24.8 dB(A) maximum manufacturer noise rating, SSO2 bearing, 4-pin connector, 12 V, 7 V starting voltage, 0.19 A maximum input current, 2.28 W maximum input power, 0 rpm at 0 percent PWM, locked rotor protection, polarity/overvoltage/overcurrent protection, and six-year warranty. Sources: S-P2-04.

Mandatory-gate results: G1 PASS; G2 PASS; G3 NOT APPLICABLE; G4 NOT APPLICABLE; G5 PASS; G6 NOT APPLICABLE; G7 PASS; G8 NOT APPLICABLE; G9 PASS; G10 PASS; G11 PASS; G12 PASS; G13 PASS; G14 PASS; G15 PASS; G16 PASS; G17 PASS.

Gate rationale: The fan is a standard 140 mm PWM component with documented electrical and mechanical data. It can support Path A/B supplementation and Path C replacement research, but fan count and manufacturer airflow ratings are not completed airflow validation.

| Criterion | Weight | Raw score | Weighted points | Criterion rationale | Evidence source IDs | Criterion evidence confidence |
| --------- | -----: | --------: | --------------: | ------------------- | ------------------- | ----------------------------- |
| Role-fit and architecture alignment | 20 | 4 | 16.0 | High-quality 140 mm PWM fan aligns with quiet sustained airflow planning for single RTX 3090 paths. | S-P2-04 | MODERATE |
| Stability and reliability posture | 15 | 4 | 12.0 | Bearing, protection, and warranty details are documented; direct long-run validation is absent. | S-P2-04 | MODERATE |
| Linux-first compatibility | 12 | 3 | 7.2 | Standard PWM supports Linux-independent hardware control, but sensor/control behavior depends on motherboard. | S-P2-04 | MODERATE |
| Thermal and acoustic suitability | 10 | 3 | 6.0 | Official airflow/noise data is useful but not measured in the exact cases or filters. | S-P2-04 | LOW to MODERATE |
| Electrical and power-delivery suitability | 10 | 3 | 6.0 | 0.19 A maximum current supports header planning; multiple fans still require current-budget review. | S-P2-04 | MODERATE |
| Physical integration and serviceability | 8 | 4 | 6.4 | Standard 25 mm thickness fits common mounts; gasket/pad thickness and cable path must be reviewed. | S-P2-04 | MODERATE |
| Expansion and bounded-configurability support | 7 | 3 | 4.2 | Useful across 140 mm mounts; not a proof that every chassis path needs replacement fans. | S-P2-04 | MODERATE |
| Validation burden and evidence quality | 6 | 3 | 3.6 | Official exact-model specs are strong; exact-model independent airflow/noise data was not used as direct validation. | S-P2-04 | MODERATE |
| Lifecycle, firmware, and support posture | 5 | 4 | 4.0 | Current product documentation and warranty support are present; no firmware applies. | S-P2-04 | MODERATE |
| Supply continuity and replacement posture | 4 | 3 | 2.4 | Official product documentation supports replacement research; supply is not procurement authorization. | S-P2-04 | MODERATE |
| Windows-compatible workflow feasibility | 3 | 3 | 1.8 | OS criterion is weakly applicable; Windows behavior is not validated. | S-P2-04 | MODERATE |

Total weighted score: 69.6 / 100.

Overall evidence confidence: MODERATE for official specifications; LOW to MODERATE for measured behavior. Validation-status distinction: documentation review completed; direct micro blAIne airflow/acoustic validation not performed. Candidate status: ELIGIBLE CANDIDATE; VALIDATION REQUIRED. Source summary: Noctua official specifications. Known strengths: standard PWM, documented current draw, strong 140 mm airflow posture, 0 rpm PWM support. Known tradeoffs: not every Phase 1 chassis requires replacement fans; 140 mm placement may not match every mount or airflow plan. Known conflicts: none decisive. Unresolved questions: exact fan count, hub/header load, filter restriction, acoustic behavior, GPU memory temperature impact. Cross-component dependencies: chassis path, motherboard fan headers, NA-FH1 or integrated repeater if needed, RTX 3090 intake path. Required validation: CONFIGURATION REVIEW REQUIRED; THERMAL VALIDATION REQUIRED; ACOUSTIC VALIDATION REQUIRED; LINUX VALIDATION REQUIRED. Research date: 2026-07-13. Rubric version: Local AI Workstation blAIne Candidate Parts Selection Rubric v1. Candidate-only boundary statement: internal candidate research only; not final selection, not a purchase recommendation, and not Build Offering activation.

### AF-03 - Noctua NF-A12x25 G2 PWM

Candidate identifier: AF-03. Manufacturer: Noctua. Exact model: NF-A12x25 G2 PWM. Hardware revision: current Noctua product documentation reviewed. Component category: chassis fan / airflow component. Applicable provisional paths: Path A, Path B, and Path C as 120 mm fan supplementation or replacement where the chassis mount supports 120 mm fans.

Key official specifications: 120 x 120 x 25 mm square frame, 0-1800 rpm, 107.3 m3/h maximum airflow, 3.14 mm H2O maximum static pressure, 22.5 dB(A) maximum manufacturer noise rating, SSO2 bearing, 4-pin connector, 12 V, 7 V starting voltage, 0.15 A maximum input current, 1.8 W maximum input power, 0 rpm at 0 percent PWM, locked rotor protection, polarity/overvoltage/overcurrent protection, and six-year warranty. Sources: S-P2-05.

Mandatory-gate results: G1 PASS; G2 PASS; G3 NOT APPLICABLE; G4 NOT APPLICABLE; G5 PASS; G6 NOT APPLICABLE; G7 PASS; G8 NOT APPLICABLE; G9 PASS; G10 PASS; G11 PASS; G12 PASS; G13 PASS; G14 PASS; G15 PASS; G16 PASS; G17 PASS.

Gate rationale: The fan is a standard 120 mm PWM component with documented electrical and mechanical details. It is relevant where 120 mm mounts, radiator positions, rear exhaust, or high-static-pressure filtered intake positions are selected later.

| Criterion | Weight | Raw score | Weighted points | Criterion rationale | Evidence source IDs | Criterion evidence confidence |
| --------- | -----: | --------: | --------------: | ------------------- | ------------------- | ----------------------------- |
| Role-fit and architecture alignment | 20 | 4 | 16.0 | 120 mm PWM fan supports practical rear/top/side airflow planning without proprietary software. | S-P2-05 | MODERATE |
| Stability and reliability posture | 15 | 4 | 12.0 | Bearing, protection, and warranty details support reliability posture at documentation level. | S-P2-05 | MODERATE |
| Linux-first compatibility | 12 | 3 | 7.2 | Standard PWM is hardware-level; Linux behavior depends on board controls and sensor visibility. | S-P2-05 | MODERATE |
| Thermal and acoustic suitability | 10 | 3 | 6.0 | Official pressure and airflow data support plausibility; exact measured case/filter behavior is untested. | S-P2-05 | LOW to MODERATE |
| Electrical and power-delivery suitability | 10 | 3 | 6.0 | 0.15 A maximum current is favorable for headers; multi-fan totals must still be calculated. | S-P2-05 | MODERATE |
| Physical integration and serviceability | 8 | 4 | 6.4 | Standard 25 mm 120 mm frame supports broad mounting; cable and gasket thickness still require review. | S-P2-05 | MODERATE |
| Expansion and bounded-configurability support | 7 | 3 | 4.2 | Useful across many fan positions; does not prove replacement of included fans is required. | S-P2-05 | MODERATE |
| Validation burden and evidence quality | 6 | 3 | 3.6 | Official exact-model specs are clear; direct exact-build validation remains absent. | S-P2-05 | MODERATE |
| Lifecycle, firmware, and support posture | 5 | 4 | 4.0 | Current product documentation and warranty support are present; no firmware applies. | S-P2-05 | MODERATE |
| Supply continuity and replacement posture | 4 | 3 | 2.4 | Official product documentation supports replacement research; supply is not procurement authorization. | S-P2-05 | MODERATE |
| Windows-compatible workflow feasibility | 3 | 3 | 1.8 | OS criterion is weakly applicable; Windows behavior is not validated. | S-P2-05 | MODERATE |

Total weighted score: 69.6 / 100.

Overall evidence confidence: MODERATE for official specifications; LOW to MODERATE for measured behavior. Validation-status distinction: documentation review completed; direct micro blAIne airflow/acoustic validation not performed. Candidate status: ELIGIBLE CANDIDATE; VALIDATION REQUIRED. Source summary: Noctua official specifications. Known strengths: high documented pressure for 120 mm positions, low documented current, standard PWM. Known tradeoffs: 120 mm fan count alone is not airflow proof; may be less useful than 140/180 mm positions in some chassis paths. Known conflicts: none decisive. Unresolved questions: exact fan count, top/rear orientation, filter restriction, header load, acoustic behavior. Cross-component dependencies: chassis, motherboard, hub/repeater, CPU cooler, RTX 3090 airflow path. Required validation: CONFIGURATION REVIEW REQUIRED; THERMAL VALIDATION REQUIRED; ACOUSTIC VALIDATION REQUIRED; LINUX VALIDATION REQUIRED. Research date: 2026-07-13. Rubric version: Local AI Workstation blAIne Candidate Parts Selection Rubric v1. Candidate-only boundary statement: internal candidate research only; not final selection, not a purchase recommendation, and not Build Offering activation.

## 14. GPU-Support Candidate Research

### GS-01 - Fractal Torrent Integrated GPU Support Bracket

Candidate identifier: GS-01. Manufacturer: Fractal Design. Exact model: Torrent integrated GPU support bracket included with CH-03 Torrent Black Solid. Hardware revision: exact bracket revision not selected. Component category: GPU support / anti-sag hardware. Applicable provisional path: Path C.

Key official specifications: CH-03 package contents list one GPU support bracket in the non-RGB Black Solid package; CH-03 also documents seven expansion slots, 423 mm GPU clearance with front fan mounted, 188 mm CPU cooler height, front and bottom filters, and the integrated fan package. Sources: S-P2-06.

Mandatory-gate results: G1 PASS; G2 PASS; G3 NOT APPLICABLE; G4 NOT APPLICABLE; G5 PASS; G6 NOT APPLICABLE; G7 PASS; G8 NOT APPLICABLE; G9 PASS; G10 PASS; G11 PASS; G12 PASS; G13 PASS; G14 PASS; G15 PASS; G16 PASS; G17 PASS.

Gate rationale: The bracket is integrated with Path C's chassis and avoids third-party dimensional guessing. Documentation-level compatibility does not prove that it contacts the exact future RTX 3090 at a safe point or remains secure in transport.

| Criterion | Weight | Raw score | Weighted points | Criterion rationale | Evidence source IDs | Criterion evidence confidence |
| --------- | -----: | --------: | --------------: | ------------------- | ------------------- | ----------------------------- |
| Role-fit and architecture alignment | 20 | 4 | 16.0 | Integrated support aligns with one heavy RTX 3090 in the airflow-sensitive chassis path. | S-P2-06 | MODERATE |
| Stability and reliability posture | 15 | 3 | 9.0 | Chassis integration is favorable, but long-term loading and transport behavior need validation. | S-P2-06 | MODERATE |
| Linux-first compatibility | 12 | 3 | 7.2 | Passive support hardware is OS-independent; criterion is weakly applicable. | S-P2-06 | MODERATE |
| Thermal and acoustic suitability | 10 | 3 | 6.0 | Support should not obstruct fans by design, but exact contact point and airflow impact must be checked. | S-P2-06 | LOW to MODERATE |
| Electrical and power-delivery suitability | 10 | 3 | 6.0 | Passive bracket should not affect power electrically if isolated and correctly placed; inspection required. | S-P2-06 | LOW to MODERATE |
| Physical integration and serviceability | 8 | 4 | 6.4 | Integrated bracket reduces fit uncertainty but must be checked for removal order and GPU shroud/backplate contact. | S-P2-06 | MODERATE |
| Expansion and bounded-configurability support | 7 | 3 | 4.2 | Good for Path C; not transferable to CH-01 or CH-02. | S-P2-06 | MODERATE |
| Validation burden and evidence quality | 6 | 3 | 3.6 | Official package evidence exists; exact GPU support testing is absent. | S-P2-06 | MODERATE |
| Lifecycle, firmware, and support posture | 5 | 3 | 3.0 | Chassis accessory support is documented; no firmware applies. | S-P2-06 | MODERATE |
| Supply continuity and replacement posture | 4 | 3 | 2.4 | Included accessory is path-specific; replacement continuity must be checked later. | S-P2-06 | MODERATE |
| Windows-compatible workflow feasibility | 3 | 3 | 1.8 | Passive hardware is OS-independent; Windows criterion is weakly applicable. | S-P2-06 | MODERATE |

Total weighted score: 65.6 / 100.

Overall evidence confidence: MODERATE for inclusion and chassis fit; LOW to MODERATE for exact GPU contact behavior. Validation-status distinction: documentation review completed; direct micro blAIne mechanical and transport validation not performed. Candidate status: ELIGIBLE CANDIDATE; VALIDATION REQUIRED. Source summary: Fractal official Torrent specifications and package contents. Known strengths: integrated with CH-03, avoids separate mounting ecosystem, supports Path C. Known tradeoffs: path-specific and not useful for CH-01/CH-02. Known conflicts: none decisive. Unresolved questions: RTX 3090 shroud/backplate contact point, obstruction of bottom airflow, service removal order, transport stability. Cross-component dependencies: exact RTX 3090, motherboard slot location, bottom fan layout, PSU cable route. Required validation: CONFIGURATION REVIEW REQUIRED; BENCH VALIDATION REQUIRED; THERMAL VALIDATION REQUIRED; LOAD/STABILITY VALIDATION REQUIRED; CLIENT-SPECIFIC VALIDATION REQUIRED for transport/placement. Research date: 2026-07-13. Rubric version: Local AI Workstation blAIne Candidate Parts Selection Rubric v1. Candidate-only boundary statement: internal candidate research only; not final selection, not a purchase recommendation, and not Build Offering activation.

### GS-02 - Lian Li GB-001X Anti-Sag Bracket

Candidate identifier: GS-02. Manufacturer: Lian Li Industrial Co., Ltd. Exact model: GB-001X anti-sag bracket for graphics cards. Hardware revision: exact kit revision not selected. Component category: GPU support / anti-sag hardware. Applicable provisional paths: Path B and Path C with ATX/E-ATX motherboards; Path A remains UNKNOWN because MB-01 is microATX and the official page states ATX/E-ATX compatibility.

Key official specifications: official Lian Li page identifies GB-001 / GB-001X as an anti-sag bracket for graphics cards, compatible with ATX and E-ATX sized motherboards, intended to prevent graphics-card deformation, remove stress on the motherboard, and avoid restricting airflow while retaining support structure. Sources: S-P2-13.

Mandatory-gate results: G1 PASS; G2 UNKNOWN; G3 NOT APPLICABLE; G4 NOT APPLICABLE; G5 PASS; G6 NOT APPLICABLE; G7 UNKNOWN; G8 NOT APPLICABLE; G9 UNKNOWN; G10 PASS; G11 PASS; G12 PASS; G13 UNKNOWN; G14 UNKNOWN; G15 PASS; G16 PASS; G17 UNKNOWN.

Gate rationale: The official page supports ATX/E-ATX use but does not establish microATX compatibility, exact standoff/header clearance, exact RTX 3090 contact point, electrical isolation, or transport retention. It remains a conditional candidate only.

| Criterion | Weight | Raw score | Weighted points | Criterion rationale | Evidence source IDs | Criterion evidence confidence |
| --------- | -----: | --------: | --------------: | ------------------- | ------------------- | ----------------------------- |
| Role-fit and architecture alignment | 20 | 3 | 12.0 | A mechanically simple bracket is relevant for heavy RTX 3090 cards, but path applicability is incomplete. | S-P2-13 | LOW to MODERATE |
| Stability and reliability posture | 15 | 3 | 9.0 | Standoff-mounted support is preferable to adhesive-only support, but exact retention and load behavior are unvalidated. | S-P2-13 | LOW to MODERATE |
| Linux-first compatibility | 12 | 3 | 7.2 | Passive hardware is OS-independent; criterion is weakly applicable. | S-P2-13 | MODERATE |
| Thermal and acoustic suitability | 10 | 3 | 6.0 | Official airflow non-restriction claim is useful but not validated with RTX 3090 fan geometry. | S-P2-13 | LOW |
| Electrical and power-delivery suitability | 10 | 3 | 6.0 | Passive bracket should not affect power if installed clear of exposed contacts; electrical isolation must be inspected. | S-P2-13 | LOW |
| Physical integration and serviceability | 8 | 3 | 4.8 | ATX/E-ATX support is documented; mATX, headers, storage, and service removal remain unresolved. | S-P2-13 | LOW to MODERATE |
| Expansion and bounded-configurability support | 7 | 3 | 4.2 | May preserve GPU support without occupying slots, but add-in/header interference remains open. | S-P2-13 | LOW to MODERATE |
| Validation burden and evidence quality | 6 | 2 | 2.4 | Official source is sparse and exact dimensional documentation was not captured. | S-P2-13 | LOW |
| Lifecycle, firmware, and support posture | 5 | 3 | 3.0 | Product page exists; no firmware applies. | S-P2-13 | LOW to MODERATE |
| Supply continuity and replacement posture | 4 | 3 | 2.4 | Official product page supports candidate tracking; replacement posture requires later review. | S-P2-13 | LOW to MODERATE |
| Windows-compatible workflow feasibility | 3 | 3 | 1.8 | Passive hardware is OS-independent; Windows criterion is weakly applicable. | S-P2-13 | MODERATE |

Total weighted score: 58.8 / 100.

Overall evidence confidence: LOW to MODERATE. Validation-status distinction: documentation review partially completed; direct mechanical validation not performed. Candidate status: CONDITIONAL CANDIDATE; VALIDATION REQUIRED. Source summary: Lian Li official product page. Known strengths: simple anti-sag purpose, ATX/E-ATX documentation, airflow non-restriction claim. Known tradeoffs: sparse dimensions, mATX uncertainty, header/storage interference risk. Known conflicts: cannot be advanced for Path A without microATX documentation or direct configuration validation. Unresolved questions: exact board compatibility, contact point, electrical isolation, lower fan clearance, add-in card clearance, transport retention. Cross-component dependencies: exact motherboard, chassis, RTX 3090 cooler/shroud, lower headers, storage devices. Required validation: DOCUMENTATION REVIEW REQUIRED; CONFIGURATION REVIEW REQUIRED; BENCH VALIDATION REQUIRED; CLIENT-SPECIFIC VALIDATION REQUIRED for transport/placement. Research date: 2026-07-13. Rubric version: Local AI Workstation blAIne Candidate Parts Selection Rubric v1. Candidate-only boundary statement: internal candidate research only; not final selection, not a purchase recommendation, and not Build Offering activation.

## 15. PSU-Native Power-Cabling Research

Power-cabling safety rules applied in this artifact:

- modular PSU cables are not interchangeable between unrelated PSU brands or models
- connector fit must not be treated as electrical pinout compatibility
- only the exact PSU-native cable set documented for the exact PSU model and revision may advance
- Seasonic and be quiet! modular cables must not be mixed
- generic modular PSU cables, marketplace replacement cables, unsupported extensions, unverified adapters, and splitters are excluded
- the default RTX 3090 multi-connector posture is one dedicated PSU cable per GPU 8-pin input
- exact shipped cable set, cable gauge, connector seating, bend space, retention, side-panel clearance, routing, and strain relief require inspection
- heat-damaged, modified, loose, discolored, or provenance-unknown GPU power cables are excluded

Connector distinction:

- NVIDIA RTX 3090 Founders Edition: card-side NVIDIA 12-pin connector fed by NVIDIA's included adapter from two PCIe 8-pin PSU cables.
- Partner RTX 3090 examples: PCIe 8-pin inputs may be 2x 8-pin or 3x 8-pin depending on exact card.
- 12VHPWR: later 16-pin high-power connector system, not the RTX 3090 FE 12-pin connector.
- 12V-2x6: later revised 16-pin high-power connector system, not the RTX 3090 FE 12-pin connector.

### PWR-01 - Seasonic VERTEX GX-1000 ATX 3.1 Native PCIe 8/6-Pin Cable Implementation

Candidate identifier: PWR-01. Manufacturer: Seasonic. Exact model: VERTEX GX-1000 ATX 3.1 native shipped PCIe 8/6-pin cable implementation. Hardware revision: Seasonic documents VERTEX transition from 12VHPWR to 12V-2x6 for modern 16-pin cables; exact shipped revision must be inspected. Component category: PSU-native GPU power cabling. Applicable provisional paths: Path A, Path B, and Path C when PSU-01 is used.

Key official specifications: VERTEX GX ATX 3.1 line is fully modular and ATX 3.1 / PCIe 5.1 compatible; Seasonic lists 1000 W continuous power, 160 x 150 x 86 mm dimensions, 135 mm FDB fan, protections, 12-year warranty, and for the 1000 W class cable table lists PCIe 8/6-pin cables with one connector per cable and three cables at 950 mm. Seasonic also notes transition from 12VHPWR to 12V-2x6 for the modern 16-pin cable and gives insertion/bend cautions for 12V-2x6. Sources: S-P2-09.

Mandatory-gate results: G1 PASS; G2 PASS; G3 NOT APPLICABLE; G4 NOT APPLICABLE; G5 PASS; G6 PASS; G7 PASS; G8 NOT APPLICABLE; G9 PASS; G10 PASS; G11 PASS; G12 PASS; G13 PASS; G14 PASS; G15 PASS; G16 PASS; G17 PASS.

Gate rationale: The official cable table supports the default dedicated-cable posture for the RTX 3090 FE adapter path and the representative ASUS 3x 8-pin path, provided the exact shipped PSU cable set is present, undamaged, native to the PSU, and routed without unsafe bend or strain.

Implementation notes:

- NVIDIA RTX 3090 Founders Edition: use two dedicated Seasonic native PCIe 8/6-pin cables into NVIDIA's included FE adapter; the card-side FE 12-pin is not 12VHPWR and not 12V-2x6.
- Representative 2x 8-pin partner RTX 3090: use two dedicated native PCIe 8/6-pin cables.
- Representative 3x 8-pin partner RTX 3090: use three dedicated native PCIe 8/6-pin cables.
- Do not use the Seasonic 12VHPWR or 12V-2x6 cable for the RTX 3090 FE 12-pin adapter path.

| Criterion | Weight | Raw score | Weighted points | Criterion rationale | Evidence source IDs | Criterion evidence confidence |
| --------- | -----: | --------: | --------------: | ------------------- | ------------------- | ----------------------------- |
| Role-fit and architecture alignment | 20 | 4 | 16.0 | Three native single-connector PCIe cables align with single RTX 3090 connector diversity. | S-P2-09, S-P1-RTX-01, S-P1-RTX-02 | MODERATE |
| Stability and reliability posture | 15 | 4 | 12.0 | Native PSU cables and protections are documented; physical cable condition must still be inspected. | S-P2-09 | MODERATE |
| Linux-first compatibility | 12 | 3 | 7.2 | Passive cabling is OS-independent; Linux monitoring depends on other devices or instrumentation. | S-P2-09 | MODERATE |
| Thermal and acoustic suitability | 10 | 3 | 6.0 | Cable routing can preserve airflow, but connector temperature and bend behavior are not directly validated. | S-P2-09 | LOW to MODERATE |
| Electrical and power-delivery suitability | 10 | 4 | 8.0 | Dedicated native PCIe cable count supports FE, 2x8, and 3x8 RTX 3090 patterns at documentation level. | S-P2-09, S-P1-RTX-01, S-P1-RTX-02 | MODERATE |
| Physical integration and serviceability | 8 | 4 | 6.4 | 950 mm cable length supports routing in Phase 1 chassis, but side-panel bend and strain relief require inspection. | S-P2-09 | MODERATE |
| Expansion and bounded-configurability support | 7 | 3 | 4.2 | Good for one RTX 3090; future storage/fan accessory loads remain later work. | S-P2-09 | MODERATE |
| Validation burden and evidence quality | 6 | 3 | 3.6 | Official cable table is strong; exact shipped set, cable gauge, and direct load testing remain open. | S-P2-09 | MODERATE |
| Lifecycle, firmware, and support posture | 5 | 4 | 4.0 | Current product page and warranty posture support lifecycle tracking; no firmware applies. | S-P2-09 | MODERATE |
| Supply continuity and replacement posture | 4 | 3 | 2.4 | Official product documentation supports replacement research; no cable purchase guidance is created. | S-P2-09 | MODERATE |
| Windows-compatible workflow feasibility | 3 | 3 | 1.8 | Cabling is OS-independent; Windows behavior is not separately validated. | S-P2-09 | MODERATE |

Total weighted score: 71.6 / 100.

Overall evidence confidence: MODERATE for official cable count; LOW to MODERATE for exact cable condition and load behavior. Validation-status distinction: documentation review completed; direct load, connector-temperature, and routing validation not performed. Candidate status: ELIGIBLE CANDIDATE; VALIDATION REQUIRED. Source summary: Seasonic official product specifications and cable table. Known strengths: three native single-connector PCIe cables, documented 12V-2x6 revision note, compact PSU length. Known tradeoffs: exact shipped revision and cable condition must be verified. Known conflicts: none decisive for PSU-01 with representative RTX 3090 patterns. Unresolved questions: exact cable gauge, shipped set, connector wear, side-panel bend, strain relief, connector temperature under load. Cross-component dependencies: exact RTX 3090, chassis, PSU bay, side panel, GPU support, fan routing. Required validation: DOCUMENTATION REVIEW REQUIRED; CONFIGURATION REVIEW REQUIRED; BENCH VALIDATION REQUIRED; LOAD/STABILITY VALIDATION REQUIRED; THERMAL VALIDATION REQUIRED; CLIENT-SPECIFIC VALIDATION REQUIRED for placement/cable inspection. Research date: 2026-07-13. Rubric version: Local AI Workstation blAIne Candidate Parts Selection Rubric v1. Candidate-only boundary statement: internal candidate research only; not final selection, not a purchase recommendation, and not Build Offering activation.

### PWR-02 - be quiet! Straight Power 12 1200W BN517 Native GPU-Cable Implementation

Candidate identifier: PWR-02. Manufacturer: be quiet!. Exact model: Straight Power 12 1200W BN517 native GPU-cable implementation. Hardware revision: exact shipped cable set and cable topology not selected. Component category: PSU-native GPU power cabling. Applicable provisional paths: Path C branch using PSU-02; possible Path A/B reconsideration only if PSU-02 is later retained.

Key official specifications: Straight Power 12 1200W BN517 is ATX 3.1, continuous 1200 W, single 12 V rail, 180 x 150 x 86 mm, modular cables, maximum cable length up to 100 cm, two 12V-2x6 cables, four PCIe 6+2-pin GPU connectors, 10 total cables, 135 mm Silent Wings fan, protections, 10-year warranty, and article number BN517. Sources: S-P2-10.

Mandatory-gate results: G1 PASS; G2 PASS; G3 NOT APPLICABLE; G4 NOT APPLICABLE; G5 PASS; G6 UNKNOWN; G7 PASS; G8 NOT APPLICABLE; G9 PASS; G10 PASS; G11 PASS; G12 PASS; G13 UNKNOWN; G14 PASS; G15 PASS; G16 PASS; G17 UNKNOWN.

Gate rationale: The official page documents four PCIe 6+2 GPU connectors but does not clearly establish one independent native PCIe cable per 8-pin GPU input for the default 3x 8-pin RTX 3090 posture. The 12V-2x6 cables are not substitutes for the RTX 3090 FE 12-pin adapter path. G6 and G17 remain UNKNOWN until the exact shipped cable topology and manufacturer-supported routing are verified.

Implementation notes:

- NVIDIA RTX 3090 Founders Edition: requires two PCIe 8-pin inputs to the NVIDIA FE adapter; use only be quiet! native PCIe 6+2 connectors documented for BN517 and verify whether they are on separate cables.
- Representative 2x 8-pin partner RTX 3090: plausible only if two dedicated native PCIe cable runs are verified.
- Representative 3x 8-pin partner RTX 3090: RESEARCH GAP under the default one-dedicated-cable-per-input posture until exact independent cable topology or explicit manufacturer documentation supports the intended implementation.
- Do not use a 12V-2x6 cable for the RTX 3090 FE 12-pin connector.
- Do not mix be quiet! and Seasonic modular cables.

| Criterion | Weight | Raw score | Weighted points | Criterion rationale | Evidence source IDs | Criterion evidence confidence |
| --------- | -----: | --------: | --------------: | ------------------- | ------------------- | ----------------------------- |
| Role-fit and architecture alignment | 20 | 3 | 12.0 | High PSU headroom can fit an airflow-sensitive path, but cable topology uncertainty weakens single-RTX-3090 suitability. | S-P2-10, S-P1-RTX-01, S-P1-RTX-02 | LOW to MODERATE |
| Stability and reliability posture | 15 | 4 | 12.0 | Protections, capacitor posture, fan, and warranty are documented; exact cable behavior is unresolved. | S-P2-10 | MODERATE |
| Linux-first compatibility | 12 | 3 | 7.2 | Passive cabling is OS-independent; monitoring depends on other devices or instrumentation. | S-P2-10 | MODERATE |
| Thermal and acoustic suitability | 10 | 3 | 6.0 | Manufacturer fan/noise specs are documented, but connector temperatures and exact micro blAIne acoustics are unvalidated. | S-P2-10 | LOW to MODERATE |
| Electrical and power-delivery suitability | 10 | 2 | 4.0 | Four PCIe connectors are documented, but independent cable count per GPU input remains UNKNOWN for 3x8. | S-P2-10, S-P1-RTX-02 | LOW |
| Physical integration and serviceability | 8 | 3 | 4.8 | 180 mm PSU and up-to-100 cm cable statement are usable; top-PSU routing and side-panel bend need review. | S-P2-10 | LOW to MODERATE |
| Expansion and bounded-configurability support | 7 | 3 | 4.2 | Electrical headroom is broad, but unresolved cabling limits advancement. | S-P2-10 | LOW to MODERATE |
| Validation burden and evidence quality | 6 | 2 | 2.4 | Official specs exist, but the material dedicated-cable question remains unresolved. | S-P2-10 | LOW |
| Lifecycle, firmware, and support posture | 5 | 4 | 4.0 | Current model page and warranty posture are documented; no firmware applies. | S-P2-10 | MODERATE |
| Supply continuity and replacement posture | 4 | 3 | 2.4 | Official model page supports tracking; replacement cable research must remain exact-model only. | S-P2-10 | LOW to MODERATE |
| Windows-compatible workflow feasibility | 3 | 3 | 1.8 | Cabling is OS-independent; Windows behavior is not separately validated. | S-P2-10 | MODERATE |

Total weighted score: 60.8 / 100.

Overall evidence confidence: LOW to MODERATE for cabling; MODERATE for general PSU specifications. Validation-status distinction: documentation review partially completed; direct cable, load, connector-temperature, and routing validation not performed. Candidate status: RESEARCH GAP; CONDITIONAL CANDIDATE; VALIDATION REQUIRED. Source summary: be quiet! official product page and technical data. Known strengths: high wattage headroom, ATX 3.1 posture, four PCIe 6+2 connectors, two 12V-2x6 cables, long cable statement. Known tradeoffs: exact independent PCIe cable topology for 3x8 RTX 3090 is unresolved; larger 180 mm PSU affects routing. Known conflicts: 3x8 RTX 3090 branch cannot advance under the default dedicated-cable posture without exact cable-topology evidence. Unresolved questions: connector-per-cable topology, cable gauge, shipped set, manufacturer support for intended GPU pattern, bend/strain path, connector temperature. Cross-component dependencies: exact RTX 3090, CH-03 top-PSU routing, side-panel clearance, GPU support, fan path. Required validation: DOCUMENTATION REVIEW REQUIRED; CONFIGURATION REVIEW REQUIRED; BENCH VALIDATION REQUIRED; LOAD/STABILITY VALIDATION REQUIRED; THERMAL VALIDATION REQUIRED; CLIENT-SPECIFIC VALIDATION REQUIRED for placement/cable inspection. Research date: 2026-07-13. Rubric version: Local AI Workstation blAIne Candidate Parts Selection Rubric v1. Candidate-only boundary statement: internal candidate research only; not final selection, not a purchase recommendation, and not Build Offering activation.

## 16. Fan-Control Or Hub Research

### FH-01 - Corsair 5000D AIRFLOW Integrated PWM Fan Repeater

Candidate identifier: FH-01. Manufacturer: Corsair. Exact model: integrated PWM fan repeater included in Corsair 5000D AIRFLOW Black, SKU CC-9011210-WW. Hardware revision: exact repeater revision not selected. Component category: fan-control hardware. Applicable provisional path: Path B when CH-02 is selected.

Key official specifications: Corsair states the 5000D AIRFLOW includes two CORSAIR AirGuide 120 mm fans and a PWM fan repeater that controls the included fans, with connections for up to six total fans from a single 4-pin PWM motherboard header. The case supports up to 10x 120 mm or 4x 140 mm fans, 25 mm cable-routing depth, and front/side/top fan positions. Sources: S-P2-07.

Mandatory-gate results: G1 PASS; G2 PASS; G3 NOT APPLICABLE; G4 NOT APPLICABLE; G5 UNKNOWN; G6 NOT APPLICABLE; G7 PASS; G8 NOT APPLICABLE; G9 PASS; G10 PASS; G11 PASS; G12 PASS; G13 PASS; G14 PASS; G15 PASS; G16 PASS; G17 UNKNOWN.

Gate rationale: The integrated repeater is path-specific and useful for CH-02 fan grouping, but total current source, per-port behavior, tachometer reporting, and failure behavior require exact manual review and configuration validation.

| Criterion | Weight | Raw score | Weighted points | Criterion rationale | Evidence source IDs | Criterion evidence confidence |
| --------- | -----: | --------: | --------------: | ------------------- | ------------------- | ----------------------------- |
| Role-fit and architecture alignment | 20 | 4 | 16.0 | Integrated repeater supports a coherent CH-02 fan plan without proprietary software dependence. | S-P2-07 | MODERATE |
| Stability and reliability posture | 15 | 3 | 9.0 | Fewer motherboard headers may be used, but exact power distribution and failure behavior are incomplete. | S-P2-07 | LOW to MODERATE |
| Linux-first compatibility | 12 | 3 | 7.2 | Single 4-pin PWM header control is Linux-independent at hardware level; sensor reporting remains board-dependent. | S-P2-07 | MODERATE |
| Thermal and acoustic suitability | 10 | 3 | 6.0 | Synchronized fan control can help, but fan curve and measured acoustics are unvalidated. | S-P2-07 | LOW to MODERATE |
| Electrical and power-delivery suitability | 10 | 3 | 6.0 | Six-fan control is documented; current source and limits require manual/header review. | S-P2-07 | LOW |
| Physical integration and serviceability | 8 | 4 | 6.4 | Integrated device simplifies cable routing in CH-02; access and replacement need review. | S-P2-07 | MODERATE |
| Expansion and bounded-configurability support | 7 | 3 | 4.2 | Supports additional fans within CH-02; not transferable to other chassis paths. | S-P2-07 | MODERATE |
| Validation burden and evidence quality | 6 | 3 | 3.6 | Official product page documents the repeater; detailed electrical behavior remains incomplete. | S-P2-07 | LOW to MODERATE |
| Lifecycle, firmware, and support posture | 5 | 3 | 3.0 | Integrated case accessory support is documented; no firmware applies. | S-P2-07 | MODERATE |
| Supply continuity and replacement posture | 4 | 3 | 2.4 | Integrated replacement posture is chassis-specific and requires later parts review. | S-P2-07 | LOW to MODERATE |
| Windows-compatible workflow feasibility | 3 | 3 | 1.8 | Hardware PWM is weakly OS-specific; Windows behavior is not validated. | S-P2-07 | MODERATE |

Total weighted score: 65.6 / 100.

Overall evidence confidence: LOW to MODERATE. Validation-status distinction: documentation review partially completed; current-limit, tach, failure, and direct fan-control validation not performed. Candidate status: CONDITIONAL CANDIDATE; VALIDATION REQUIRED. Source summary: Corsair official 5000D AIRFLOW technical page. Known strengths: integrated six-fan PWM repeater, useful cable management, one-header control. Known tradeoffs: current limits and tach reporting not fully captured. Known conflicts: not applicable outside CH-02. Unresolved questions: powered or header-powered behavior, per-port control, tach reporting, total current limits, failure mode. Cross-component dependencies: chosen fans, motherboard header rating, PSU SATA if required by manual, cable routing, Linux fan control. Required validation: DOCUMENTATION REVIEW REQUIRED; CONFIGURATION REVIEW REQUIRED; BENCH VALIDATION REQUIRED; LINUX VALIDATION REQUIRED. Research date: 2026-07-13. Rubric version: Local AI Workstation blAIne Candidate Parts Selection Rubric v1. Candidate-only boundary statement: internal candidate research only; not final selection, not a purchase recommendation, and not Build Offering activation.

### FH-02 - Noctua NA-FH1

Candidate identifier: FH-02. Manufacturer: Noctua. Exact model: NA-FH1. Hardware revision: current Noctua product documentation reviewed. Component category: fan hub / control hardware. Applicable provisional paths: Path A, Path B, and Path C when motherboard fan headers or cable routing require a powered hub.

Key official specifications: 8-channel PWM fan hub, input connectors S-ATA and 4-pin PWM, 4-pin PWM fan connectors, 54 W maximum via S-ATA input, 24 W maximum via 4-pin PWM input, 5-12 V operating voltage, 93 x 43 x 12.5 mm size, compatibility with all Noctua 12 V and 5 V fans and many third-party fans, magnets for mounting, warning not to exceed fan-header current limits, S-ATA input for 12 V fans only, and six-year warranty. Sources: S-P2-08.

Mandatory-gate results: G1 PASS; G2 PASS; G3 NOT APPLICABLE; G4 NOT APPLICABLE; G5 PASS; G6 NOT APPLICABLE; G7 PASS; G8 NOT APPLICABLE; G9 PASS; G10 PASS; G11 PASS; G12 PASS; G13 PASS; G14 PASS; G15 PASS; G16 PASS; G17 PASS.

Gate rationale: The NA-FH1 is a documented powered PWM hub with clear electrical limits and Linux-independent hardware operation. It is required only when fan count, fan-current load, or cable management exceeds direct motherboard-header practicality.

| Criterion | Weight | Raw score | Weighted points | Criterion rationale | Evidence source IDs | Criterion evidence confidence |
| --------- | -----: | --------: | --------------: | ------------------- | ------------------- | ----------------------------- |
| Role-fit and architecture alignment | 20 | 4 | 16.0 | Provides practical fan grouping for sustained airflow paths without proprietary software. | S-P2-08 | MODERATE |
| Stability and reliability posture | 15 | 3 | 9.0 | Official limits and standards are documented; direct failure behavior in the exact build is untested. | S-P2-08 | MODERATE |
| Linux-first compatibility | 12 | 4 | 9.6 | Hardware PWM/SATA operation does not depend on Windows software; motherboard PWM source still needs Linux validation. | S-P2-08 | MODERATE |
| Thermal and acoustic suitability | 10 | 3 | 6.0 | Synchronized fan control can support airflow, but it does not itself prove thermal/acoustic performance. | S-P2-08 | MODERATE |
| Electrical and power-delivery suitability | 10 | 3 | 6.0 | 54 W SATA and 24 W PWM-input limits are documented; final current budget must be calculated. | S-P2-08 | MODERATE |
| Physical integration and serviceability | 8 | 4 | 6.4 | Compact hub with magnetic mounting supports serviceable cable routing if placed away from drives and heat. | S-P2-08 | MODERATE |
| Expansion and bounded-configurability support | 7 | 3 | 4.2 | Supports fan-count flexibility without changing class identity; extra hub should not be added unless required. | S-P2-08 | MODERATE |
| Validation burden and evidence quality | 6 | 3 | 3.6 | Official specs are clear; exact fan mix and failure behavior remain validation tasks. | S-P2-08 | MODERATE |
| Lifecycle, firmware, and support posture | 5 | 4 | 4.0 | Current Noctua documentation and warranty support are present; no firmware applies. | S-P2-08 | MODERATE |
| Supply continuity and replacement posture | 4 | 3 | 2.4 | Official product documentation supports replacement research; supply is not purchasing guidance. | S-P2-08 | MODERATE |
| Windows-compatible workflow feasibility | 3 | 3 | 1.8 | Hardware hub is weakly OS-specific; Windows behavior is not separately validated. | S-P2-08 | MODERATE |

Total weighted score: 69.0 / 100.

Overall evidence confidence: MODERATE. Validation-status distinction: documentation review completed; direct fan-control validation not performed. Candidate status: ELIGIBLE CANDIDATE; VALIDATION REQUIRED. Source summary: Noctua official specifications. Known strengths: powered PWM hub, documented power limits, Linux-independent hardware control, compact placement. Known tradeoffs: adds SATA-power dependency and another failure point; unnecessary if motherboard and integrated chassis control are sufficient. Known conflicts: none decisive. Unresolved questions: tachometer reporting behavior in final configuration, placement, SATA cable routing, fan-failure detection, restart behavior. Cross-component dependencies: motherboard header rating, fan count/current draw, PSU SATA cable routing, Linux fan-control visibility. Required validation: CONFIGURATION REVIEW REQUIRED; BENCH VALIDATION REQUIRED; LINUX VALIDATION REQUIRED; LOAD/STABILITY VALIDATION REQUIRED. Research date: 2026-07-13. Rubric version: Local AI Workstation blAIne Candidate Parts Selection Rubric v1. Candidate-only boundary statement: internal candidate research only; not final selection, not a purchase recommendation, and not Build Offering activation.

## 17. Thermal-Interface And Mounting Posture

### TIM-01 - Noctua NT-H2 3.5g

Candidate identifier: TIM-01. Manufacturer: Noctua. Exact model: NT-H2 3.5g. Hardware revision: current Noctua product documentation reviewed. Component category: thermal-interface material. Applicable provisional paths: Path A, Path B, and Path C where separate thermal compound is needed or where NH-D15 G2 LBC includes NT-H2.

Key official specifications: 3.5 g pack, 1.2 ml volume, 2.81 g/cm3 density, grey compound, up to three years recommended storage before use, up to five years recommended usage time on CPU, -50 C to +200 C operating temperature, not electrically conductive, non-corroding, approximately 3 large-CPU applications, 15 medium-CPU applications, 20 small-CPU applications, and three NA-CW1 cleaning wipes included. Sources: S-P2-14.

Mandatory-gate results: G1 PASS; G2 PASS; G3 NOT APPLICABLE; G4 NOT APPLICABLE; G5 PASS; G6 NOT APPLICABLE; G7 PASS; G8 NOT APPLICABLE; G9 NOT APPLICABLE; G10 PASS; G11 PASS; G12 PASS; G13 PASS; G14 PASS; G15 PASS; G16 PASS; G17 PASS.

Gate rationale: NT-H2 supports a conservative non-liquid-metal installation posture. It does not create a performance guarantee and must be applied according to the cooler manufacturer's mounting sequence and service-removal requirements.

| Criterion | Weight | Raw score | Weighted points | Criterion rationale | Evidence source IDs | Criterion evidence confidence |
| --------- | -----: | --------: | --------------: | ------------------- | ------------------- | ----------------------------- |
| Role-fit and architecture alignment | 20 | 3 | 12.0 | Suitable TIM supports serviceable CPU-cooler installation but does not drive architecture choice. | S-P2-14 | MODERATE |
| Stability and reliability posture | 15 | 4 | 12.0 | Official storage/use windows, non-conductive, and non-corroding statements support conservative service posture. | S-P2-14 | MODERATE |
| Linux-first compatibility | 12 | 4 | 9.6 | TIM is OS-independent; Linux criterion is weakly applicable. | S-P2-14 | MODERATE |
| Thermal and acoustic suitability | 10 | 3 | 6.0 | Supports thermal installation posture; no performance guarantee or exact-build thermal validation is claimed. | S-P2-14 | MODERATE |
| Electrical and power-delivery suitability | 10 | 3 | 6.0 | Non-electrically conductive statement reduces electrical risk; application quality still matters. | S-P2-14 | MODERATE |
| Physical integration and serviceability | 8 | 4 | 6.4 | Cleaning wipes and non-liquid-metal posture support service removal and reapplication. | S-P2-14 | MODERATE |
| Expansion and bounded-configurability support | 7 | 3 | 4.2 | Applies across cooler paths without changing class identity; not a performance differentiator. | S-P2-14 | MODERATE |
| Validation burden and evidence quality | 6 | 3 | 3.6 | Official material data is adequate for installation posture; exact thermal performance remains unvalidated. | S-P2-14 | MODERATE |
| Lifecycle, firmware, and support posture | 5 | 4 | 4.0 | Storage/use timing supports maintenance planning; no firmware applies. | S-P2-14 | MODERATE |
| Supply continuity and replacement posture | 4 | 3 | 2.4 | Current product documentation supports replacement research; supply is not procurement authorization. | S-P2-14 | MODERATE |
| Windows-compatible workflow feasibility | 3 | 3 | 1.8 | TIM is OS-independent; Windows behavior is not separately validated. | S-P2-14 | MODERATE |

Total weighted score: 68.0 / 100.

Overall evidence confidence: MODERATE. Validation-status distinction: documentation review completed; direct thermal validation not performed. Candidate status: ELIGIBLE CANDIDATE; VALIDATION REQUIRED. Source summary: Noctua official specifications. Known strengths: non-conductive, non-corroding, serviceable, documented storage/use periods. Known tradeoffs: not a guarantee of lower temperatures; application quality matters. Known conflicts: none decisive. Unresolved questions: final cooler included compound, exact application method, service interval, reassembly process. Cross-component dependencies: CPU cooler, AM5 heat spreader, mounting sequence, technician procedure. Required validation: DOCUMENTATION REVIEW REQUIRED; CONFIGURATION REVIEW REQUIRED; THERMAL VALIDATION REQUIRED; SERVICE VALIDATION REQUIRED. Research date: 2026-07-13. Rubric version: Local AI Workstation blAIne Candidate Parts Selection Rubric v1. Candidate-only boundary statement: internal candidate research only; not final selection, not a purchase recommendation, and not Build Offering activation.

Thermal-interface posture:

- CC-01 includes NT-H1; separate TIM is not necessarily required unless service policy standardizes on another compound.
- CC-02 includes NT-H2 and an AM5 paste guard; no separate TIM is required for that cooler unless service replacement is needed.
- CC-03 includes thermal grease; separate TIM is not necessarily required unless standard service procedure chooses another compound later.
- Unsupported contact frames, mounting-pressure modifications, and liquid-metal use are excluded in this phase.
- No liquid-metal use is recommended or authorized in Phase 2.

## 18. Mandatory-Gate Summary

| Candidate | Applicable UNKNOWN gates | Failed gates | Controlling status |
| --- | --- | --- | --- |
| CC-01 Noctua NH-U12A chromax.black | G8 | None | CONDITIONAL CANDIDATE; VALIDATION REQUIRED |
| CC-02 Noctua NH-D15 G2 LBC | G2, G8, G13 | None | CONDITIONAL CANDIDATE; VALIDATION REQUIRED |
| CC-03 be quiet! Dark Rock Pro 5 | G2, G8, G13 | None | CONDITIONAL CANDIDATE; VALIDATION REQUIRED |
| AF-01 Fractal Torrent integrated airflow package | None | None | ELIGIBLE CANDIDATE; VALIDATION REQUIRED |
| AF-02 Noctua NF-A14x25 G2 PWM | None | None | ELIGIBLE CANDIDATE; VALIDATION REQUIRED |
| AF-03 Noctua NF-A12x25 G2 PWM | None | None | ELIGIBLE CANDIDATE; VALIDATION REQUIRED |
| GS-01 Fractal Torrent integrated GPU support bracket | None | None | ELIGIBLE CANDIDATE; VALIDATION REQUIRED |
| GS-02 Lian Li GB-001X anti-sag bracket | G2, G7, G9, G13, G14, G17 | None | CONDITIONAL CANDIDATE; VALIDATION REQUIRED |
| PWR-01 Seasonic VERTEX GX-1000 native PCIe cable implementation | None | None | ELIGIBLE CANDIDATE; VALIDATION REQUIRED |
| PWR-02 be quiet! Straight Power 12 1200W BN517 native GPU-cable implementation | G6, G13, G17 | None | RESEARCH GAP; CONDITIONAL CANDIDATE; VALIDATION REQUIRED |
| FH-01 Corsair 5000D integrated PWM fan repeater | G5, G17 | None | CONDITIONAL CANDIDATE; VALIDATION REQUIRED |
| FH-02 Noctua NA-FH1 fan hub | None | None | ELIGIBLE CANDIDATE; VALIDATION REQUIRED |
| TIM-01 Noctua NT-H2 3.5g | None | None | ELIGIBLE CANDIDATE; VALIDATION REQUIRED |

UNKNOWN is not PASS. No failed gate is overridden by weighted score.

## 19. Weighted-Score Summary

| Candidate | Weighted total | Overall evidence confidence | Status summary |
| --- | ---: | --- | --- |
| CC-01 Noctua NH-U12A chromax.black | 71.6 | MODERATE overall; LOW to MODERATE thermal/acoustic | CONDITIONAL CANDIDATE; VALIDATION REQUIRED |
| CC-02 Noctua NH-D15 G2 LBC | 72.0 | MODERATE specs; LOW to MODERATE fit/service | CONDITIONAL CANDIDATE; VALIDATION REQUIRED |
| CC-03 be quiet! Dark Rock Pro 5 | 72.0 | MODERATE specs; LOW to MODERATE fit/service | CONDITIONAL CANDIDATE; VALIDATION REQUIRED |
| AF-01 Fractal Torrent integrated airflow package | 70.6 | MODERATE specs; LOW to MODERATE measured behavior | ELIGIBLE CANDIDATE; VALIDATION REQUIRED |
| AF-02 Noctua NF-A14x25 G2 PWM | 69.6 | MODERATE specs; LOW to MODERATE measured behavior | ELIGIBLE CANDIDATE; VALIDATION REQUIRED |
| AF-03 Noctua NF-A12x25 G2 PWM | 69.6 | MODERATE specs; LOW to MODERATE measured behavior | ELIGIBLE CANDIDATE; VALIDATION REQUIRED |
| GS-01 Fractal Torrent integrated GPU support bracket | 65.6 | MODERATE specs; LOW to MODERATE contact behavior | ELIGIBLE CANDIDATE; VALIDATION REQUIRED |
| GS-02 Lian Li GB-001X anti-sag bracket | 58.8 | LOW to MODERATE | CONDITIONAL CANDIDATE; VALIDATION REQUIRED |
| PWR-01 Seasonic VERTEX GX-1000 cable implementation | 71.6 | MODERATE cable count; LOW to MODERATE load behavior | ELIGIBLE CANDIDATE; VALIDATION REQUIRED |
| PWR-02 be quiet! Straight Power 12 cable implementation | 60.8 | LOW to MODERATE cabling | RESEARCH GAP; CONDITIONAL CANDIDATE; VALIDATION REQUIRED |
| FH-01 Corsair 5000D integrated PWM fan repeater | 65.6 | LOW to MODERATE | CONDITIONAL CANDIDATE; VALIDATION REQUIRED |
| FH-02 Noctua NA-FH1 fan hub | 69.0 | MODERATE | ELIGIBLE CANDIDATE; VALIDATION REQUIRED |
| TIM-01 Noctua NT-H2 3.5g | 68.0 | MODERATE | ELIGIBLE CANDIDATE; VALIDATION REQUIRED |

Small score differences are not final ranking. Category score does not establish whole-build status.

## 20. Cross-Component Thermal Analysis

CPU cooler and CPU candidate: CPU-01 and CPU-03 are lower default-TDP Phase 1 CPU candidates and align better with air-cooling-first serviceability. CPU-02 remains technically researchable but increases cooler, fan, acoustic, and combined-load validation burden.

CPU cooler and motherboard: MB-01 microATX may improve open chassis space but requires header, DIMM, and slot-clearance review. MB-02 and MB-03 ATX paths provide more board area but large coolers may still affect DIMM access and M.2 heat-sink service.

CPU cooler and RAM-clearance dependency: RAM candidates are not selected in Phase 2. Large dual-tower coolers receive UNKNOWN physical/service gates where DIMM height can change fan height, side-panel closure, or removal order.

CPU cooler and chassis: CC-01 has the least height risk. CC-02 and CC-03 nominally fit all Phase 1 chassis by published height limits, but CH-02 has the narrowest margin and must be checked with fan position, side panel, and memory height.

CPU cooler and RTX 3090 proximity: No reviewed CPU cooler directly conflicts with the primary PCIe slot by documentation alone, but exact motherboard socket-to-slot geometry and GPU backplate proximity require configuration review.

CPU heat and GPU heat interaction: Air coolers exhaust CPU heat into the chassis. Sustained RTX 3090 operation requires that CPU cooler exhaust and case exhaust do not recirculate heat into the GPU intake path.

RTX 3090 intake path: Path C has the clearest direct front/bottom intake posture from CH-03. CH-01 and CH-02 require a deliberate front/side/top/rear fan plan rather than assuming included fans are adequate.

RTX 3090 exhaust behavior: The NVIDIA FE and ASUS Strix examples have different cooler behavior and connector patterns. No Phase 2 claim validates GPU core or memory thermals.

Front intake, bottom intake, rear exhaust, and top exhaust: Path A and B need final fan count and orientation. Path C has integrated front/bottom intake but still needs rear/top exhaust review, fan-control behavior, and acoustic validation.

Positive/negative pressure implications: Positive pressure may reduce dust ingress when filters are maintained, but pressure balance is not established by fan count alone.

Dust-filter restriction: Front and bottom filters in CH-03 and filters in CH-01/CH-02 must be evaluated under load. Official airflow claims are not completed airflow validation.

Storage cooling implications: Storage candidates are Phase 3; storage heat must be revisited later, especially near front cages, M.2 heat sinks, and GPU exhaust zones.

PSU thermal zone: CH-03 top-PSU layout and CH-01/CH-02 bottom-PSU layouts create different PSU intake/exhaust and cable-routing constraints. PSU exhaust and acoustic behavior are not directly validated.

Fan-control behavior: Integrated repeaters or NA-FH1 can simplify cable routing but do not prove thermal viability. Header-current limits, tach reporting, restart behavior, and Linux fan-control behavior require validation.

Combined sustained load: No Phase 2 source validates combined CPU/GPU sustained load in any exact micro blAIne path.

Acoustic implications: Manufacturer acoustic claims and official fan ratings are documentation, not measured micro blAIne acoustics.

## 21. Cross-Component Mechanical Analysis

Cooler clearance: CC-01 is mechanically easiest. CC-02 and CC-03 are plausible but conditional because memory height, fan lift, VRM heatsinks, and CH-02 side-panel margin remain unresolved.

GPU clearance: Phase 1 RTX 3090 examples fit all Phase 1 chassis by nominal length in open layouts, but exact RTX 3090 variant length, height, thickness, power connector position, and support contact point must be checked.

GPU support: GS-01 is integrated for Path C. GS-02 is conditional for ATX/E-ATX paths and not advanced for the microATX Path A without further evidence.

GPU connector clearance: The FE adapter and 8-pin partner connectors require side-panel bend-space inspection. 12VHPWR and 12V-2x6 cables are not RTX 3090 FE adapter substitutes.

PSU dimensions: PSU-01 160 mm is mechanically easier across Phase 1 chassis. PSU-02 180 mm requires top-PSU routing review in CH-03 and bottom chamber review elsewhere.

PSU cable routing: PWR-01 supports three dedicated native PCIe cable runs by documentation. PWR-02 does not yet prove one dedicated native cable per GPU 8-pin input for 3x8 RTX 3090.

Motherboard-header access: Large CPU coolers and large GPUs may block fan, front-panel, USB, SATA, and lower-edge headers. Serviceability must be reviewed with the exact board.

Fan and radiator interference: This batch preserves air-cooling-first posture. AIO radiator paths are not advanced because CPU-01/CPU-03 do not yet justify pump/leak/service tradeoffs and no final CPU selection exists.

Drive-cage, front-fan, and storage-layout interference: CH-01 storage layout can reduce GPU clearance; Phase 3 storage decisions must revisit front fans, cages, GPU length, and cable routing.

Service access and component replacement order: A configuration that fits but requires unsafe cable pressure or excessive disassembly remains conditional. GPU removal, cooler removal, RAM access, M.2 access, and filter cleaning remain required service checks.

Side-panel closure: Side-panel closure must be tested with GPU power cables, CPU-cooler fan position, rear cable bundle, and any fan hub.

Transport stability: GPU supports must be validated for stationary use and any transport context. Adhesive-only or conductive improvised supports remain excluded.

Placement footprint: CH-03 is large and airflow-oriented. Path disposition must consider placement, dust access, side-panel access, and acoustic placement later.

## 22. Cross-Component Electrical And Cabling Analysis

PSU model and cable family: PSU-01 must use Seasonic VERTEX GX-1000 ATX 3.1 native cable set. PSU-02 must use be quiet! Straight Power 12 BN517 native cable set. The families must not be mixed.

RTX 3090 connector pattern: NVIDIA FE uses two PCIe 8-pin cables into an included adapter for the FE 12-pin connector. ASUS ROG Strix RTX 3090 uses 3x 8-pin. Other RTX 3090 cards may use different patterns.

Dedicated cable count: Default posture is one dedicated PSU cable per GPU 8-pin input. PWR-01 supports the representative FE, 2x8, and 3x8 patterns by official cable table. PWR-02 remains UNKNOWN for 3x8 under the dedicated-cable posture.

Modular-port availability: PSU-side modular port availability must be verified with CPU EPS cables, motherboard power, SATA power for hubs/storage, and GPU cable count.

Motherboard and CPU power connectors: Phase 3/4 configuration review must ensure EPS connectors are populated according to motherboard documentation and CPU power posture.

Fan-header count and limits: Fan count must be matched to motherboard header count and current limits. AF-02 at 0.19 A and AF-03 at 0.15 A support current budgeting, but totals still matter.

Powered-hub requirements: FH-02 adds SATA-power dependency. FH-01 may reduce header count in CH-02 but its exact electrical behavior remains incomplete.

SATA-power requirements: Hub usage and future storage devices must not overload or crowd cable paths.

Cable routing and connector seating: GPU power cables must seat fully, route without sharp bend or side-panel pressure, and remain inspectable. Cable strain relief must be part of bench validation.

Combined CPU/GPU sustained load and transient uncertainty: PSU wattage does not prove connector or cable suitability. Direct load/stability validation remains required.

Accessory load: Fans, hubs, storage, front-panel devices, and future add-in devices must be included in final electrical review.

Safe service posture: Heat-damaged, modified, loose, discolored, or provenance-unknown GPU power cables must be excluded.

## 23. Serviceability Analysis

A technician must later be able to:

- remove the GPU without unsafe cable pressure
- remove the CPU cooler without damaging the board or DIMMs
- access RAM
- access M.2 slots
- access SATA connectors
- access motherboard headers
- inspect GPU power connectors
- replace fans
- clean filters
- inspect GPU support
- inspect PSU cables
- replace storage
- diagnose fan failure
- perform visual inspection
- reassemble without unsafe cable pressure

Phase 2 findings:

- CC-01 is the most serviceable CPU-cooler candidate in this batch.
- CC-02 and CC-03 may provide more thermal margin but increase service complexity.
- Path C's integrated airflow and GPU support reduce some component-count uncertainty but the top-PSU layout and bottom intake path must be inspected.
- Path B with CH-02 has a useful integrated PWM repeater but requires current-limit and tach/failure behavior review.
- Path A remains attractive for service-oriented management, but the mATX GPU-support path is a research gap.

## 24. Path-Specific Integration Findings

Path A: Provisional Service-Oriented Path. CPU-01, MB-01, CH-01, PSU-01, and representative RTX 3090 envelope remain viable only conditionally after Phase 2. CC-01 is the most coherent CPU-cooling candidate. PWR-01 is coherent for FE and 3x8 RTX 3090 patterns. GPU support for MB-01 mATX in CH-01 remains a research gap. Fan plan and header behavior remain unresolved.

Path B: Provisional Expansion-Oriented Path. CPU-01 or CPU-03, MB-02, CH-01 or CH-02, PSU-01, and representative RTX 3090 envelope remain conditionally viable. CH-02's integrated PWM repeater is relevant if CH-02 is selected. GS-02 is conditional for ATX use. CC-02/CC-03 are physically plausible but memory and CH-02 side-panel margins remain unresolved.

Path C: Provisional Airflow-Sensitive Path. CPU-03 or CPU-01, MB-02 or MB-03, CH-03, PSU-01 or PSU-02, and representative RTX 3090 envelope remain conditionally viable. The CH-03 + AF-01 + GS-01 + PWR-01 branch has the clearest documentation-level Phase 2 integration evidence, but it is not final approval. The PSU-02 branch remains held for cable-topology research when a 3x8 RTX 3090 implementation is considered.

## 25. Rejected Or Excluded Candidates And Practices

Rejected or excluded practices:

- mixed-brand modular PSU cables
- cables from another PSU model without exact manufacturer compatibility documentation
- generic marketplace modular cables
- GPU power splitters
- unsupported adapters
- unverified cable extensions
- daisy-chain or pigtail GPU-power use unless exact PSU, cable, GPU, and manufacturer documentation explicitly support the intended configuration
- conductive improvised GPU supports
- supports that obstruct GPU fans
- supports that contact exposed electrical components
- supports that place unsupported pressure on a GPU shroud
- adhesive-only support as sole long-term structural support without defensible evidence
- fan configurations that exceed motherboard-header current limits
- proprietary fan controllers requiring unsupported Windows-only software without a declared Windows-specific modifier
- thermal solutions that conflict with chassis or motherboard clearance
- liquid-metal use without separate authorization
- unsupported contact-frame or mounting-pressure modifications
- whole-build conclusions based only on nominal dimensions

Rejected candidates do not count toward viable-candidate targets.

## 26. Research Gaps

Research gaps carried forward:

- exact future RTX 3090 implementation, connector position, condition, thermal pads, fan wear, VBIOS, and provenance
- exact memory height, topology, QVL, and DIMM service access
- exact motherboard fan-header count, current limits, tach reporting, and Linux fan-control behavior
- exact CH-01 and CH-02 final fan plan
- exact support solution for Path A with MB-01 microATX and CH-01
- exact GS-02 dimensional/standoff/header compatibility
- exact PWR-02 cable topology for one dedicated native cable per 8-pin GPU input
- exact shipped PSU cable set, cable gauge, and condition
- cable bend space and side-panel closure under load-ready routing
- direct GPU core and memory temperature behavior
- direct CPU-only, GPU-only, and combined-load behavior
- direct acoustic behavior
- exact storage thermal impact once Phase 3 storage candidates exist
- exact Linux and Windows-compatible device behavior later

## 27. Validation Requirements

Applicable validation tiers:

- DOCUMENTATION REVIEW REQUIRED
- CONFIGURATION REVIEW REQUIRED
- BENCH VALIDATION REQUIRED
- THERMAL VALIDATION REQUIRED
- ACOUSTIC VALIDATION REQUIRED
- LOAD/STABILITY VALIDATION REQUIRED
- LINUX VALIDATION REQUIRED
- WINDOWS-COMPATIBILITY VALIDATION REQUIRED where applicable
- CLIENT-SPECIFIC VALIDATION REQUIRED

Later validation must consider:

- CPU-only sustained load
- GPU-only sustained load
- combined CPU/GPU load
- GPU temperature
- GPU memory temperature where observable
- CPU temperature
- motherboard and VRM temperature where observable
- storage temperature once storage candidates exist
- PSU exhaust and acoustic behavior
- fan speed and noise
- thermal recovery after load
- connector temperature inspection where appropriate
- cable seating
- cable strain
- fan-control behavior
- restart behavior
- fan-failure behavior
- service access
- physical transport stability

This research does not perform those tests.

## 28. Source Register

| Source ID | Source title | Publisher | Source tier | Publication or revision date where available | Access date | Exact model or topic | Direct technical URL | Claims supported | Limitations | Evidence-confidence effect |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| S-P2-01 | NH-U12A chromax.black: Specifications | Noctua | Tier 1 | Current page, date not stated; page footer 2026 | 2026-07-13 | Noctua NH-U12A chromax.black | https://www.noctua.at/en/products/nh-u12a-chromax-black/specifications | AM5 support, height, fan specs, connector, included NT-H1 and mounting kit, warranty | Manufacturer documentation, not measured micro blAIne thermals | Raises specification confidence to MODERATE; thermal/acoustic remains LOW to MODERATE |
| S-P2-02 | NH-D15 G2 LBC: Specifications | Noctua | Tier 1 | Current page, date not stated; page footer 2026 | 2026-07-13 | Noctua NH-D15 G2 LBC | https://www.noctua.at/en/products/nh-d15-g2-lbc/specifications | AM5 support, LBC variant posture, height, fan specs, NT-H2, AM5 paste guard, mounting kit, warranty | Manufacturer documentation, not exact-build validation | Raises specification confidence to MODERATE; fit/service remains LOW to MODERATE |
| S-P2-03 | DARK ROCK PRO 5 silent high-end Air coolers from be quiet! | be quiet! | Tier 1 | Current page, copyright 2026 | 2026-07-13 | be quiet! Dark Rock Pro 5 BK036 | https://www.bequiet.com/en/cpucooler/4466 | AM5 support, dimensions, fans, PWM, current, thermal grease, approvals, warranty | Manufacturer page includes commerce elements; only technical data used; not direct validation | Raises specification confidence to MODERATE |
| S-P2-04 | NF-A14x25 G2 PWM: Specifications | Noctua | Tier 1 | Current page, date not stated; page footer 2026 | 2026-07-13 | Noctua NF-A14x25 G2 PWM | https://www.noctua.at/en/products/nf-a14x25-g2-pwm/specifications | 140 mm dimensions, speed, airflow, pressure, current, PWM behavior, protections, warranty | Manufacturer fan ratings, not measured chassis airflow | MODERATE for specs; LOW to MODERATE for measured behavior |
| S-P2-05 | NF-A12x25 G2 PWM: Specifications | Noctua | Tier 1 | Current page, date not stated; page footer 2026 | 2026-07-13 | Noctua NF-A12x25 G2 PWM | https://www.noctua.at/en/products/nf-a12x25-g2-pwm/specifications | 120 mm dimensions, speed, airflow, pressure, current, PWM behavior, protections, warranty | Manufacturer fan ratings, not measured chassis airflow | MODERATE for specs; LOW to MODERATE for measured behavior |
| S-P2-06 | Torrent - Full Tower PC Case | Fractal Design | Tier 1 | Current page, date not stated | 2026-07-13 | Fractal Design Torrent Black Solid FD-C-TOR1A-05 | https://www.fractal-design.com/products/cases/torrent/torrent/black-solid/ | Included fans, filters, GPU support bracket, GPU clearance, CPU cooler clearance, PSU length, cable space | Chassis documentation, not exact micro blAIne validation | MODERATE for integrated path facts |
| S-P2-07 | 5000D AIRFLOW Tempered Glass Mid-Tower ATX PC Case - Black | Corsair | Tier 1 | Current page, copyright 2026 | 2026-07-13 | Corsair 5000D AIRFLOW CC-9011210-WW | https://www.corsair.com/us/en/p/pc-cases/cc-9011210-ww/5000d-airflow-tempered-glass-mid-tower-atx-pc-case-black-cc-9011210-ww | Included AirGuide fans, PWM repeater, fan/radiator support, clearances, cable routing | Manufacturer page includes commerce elements; only technical data used; not direct validation | MODERATE for specs; LOW to MODERATE for repeater behavior |
| S-P2-08 | NA-FH1: Specifications | Noctua | Tier 1 | Current page, date not stated; page footer 2026 | 2026-07-13 | Noctua NA-FH1 | https://www.noctua.at/en/products/na-fh1/specifications | 8-channel PWM hub, SATA/PWM inputs, power limits, size, mounting, warnings, warranty | Manufacturer documentation; no exact fan-failure validation | MODERATE for specs |
| S-P2-09 | VERTEX GX ATX 3.1 | Seasonic | Tier 1 | Current page, copyright 2026 | 2026-07-13 | Seasonic VERTEX GX-1000 ATX 3.1 | https://seasonic.com/vertex-gx/ | ATX 3.1/PCIe 5.1 posture, dimensions, protections, cable table, PCIe cable count/length, 12VHPWR to 12V-2x6 transition note | Manufacturer documentation; exact shipped cable set and load behavior require inspection | MODERATE for cable count; LOW to MODERATE for load behavior |
| S-P2-10 | STRAIGHT POWER 12 1200W | be quiet! | Tier 1 | Current page, copyright 2026 | 2026-07-13 | be quiet! Straight Power 12 1200W BN517 | https://www.bequiet.com/en/powersupply/4108 | ATX 3.1, two 12V-2x6 cables, four PCIe 6+2 connectors, dimensions, fan/noise data, protections, warranty | Manufacturer page includes commerce elements; exact PCIe connector-per-cable topology not established | MODERATE for PSU specs; LOW for 3x8 dedicated-cable suitability |
| S-P2-11 | GeForce RTX 3090 Graphics Card | NVIDIA | Tier 1 | Current page, date not stated | 2026-07-13 | NVIDIA GeForce RTX 3090 Founders Edition | https://www.nvidia.com/en-us/geforce/graphics-cards/30-series/rtx-3090/ | FE dimensions, 350 W graphics card power, two PCIe 8-pin cables to included 12-pin adapter, dedicated-cable guidance, AIC variation warning | Reference FE only; not every partner RTX 3090 | Defines FE connector distinction and cable requirement |
| S-P2-12 | ROG Strix GeForce RTX 3090 OC Edition 24GB GDDR6X | ASUS ROG | Tier 1 | Current page, date not stated | 2026-07-13 | ROG-STRIX-RTX3090-O24G-GAMING | https://rog.asus.com/graphics-cards/graphics-cards/rog-strix/rog-strix-rtx3090-o24g-gaming-model/spec/ | Dimensions, 2.9-slot posture, 3x 8-pin connector pattern, 24 GB memory | Representative only; includes commerce elements; not selected | Defines 3x8 partner-envelope constraint |
| S-P2-13 | accessories GB-001-anti-sag bracket for graphics cards | Lian Li | Tier 1 | Current page, copyright 2026 | 2026-07-13 | Lian Li GB-001X anti-sag bracket | https://lian-li.com/product/gb-001/ | ATX/E-ATX compatibility, anti-sag purpose, airflow non-restriction claim | Sparse dimensions; no mATX support captured; not direct validation | LOW to MODERATE |
| S-P2-14 | NT-H2 3.5g: Specifications | Noctua | Tier 1 | Current page, date not stated; page footer 2026 | 2026-07-13 | Noctua NT-H2 3.5g | https://www.noctua.at/en/products/nt-h2-3-5g/specifications | Weight, storage/use timing, operating temperature, non-conductive, non-corroding, cleaning wipes | TIM documentation, not thermal guarantee | MODERATE |
| S-P1-RTX-01 | 3090 & 3090 Ti Graphics Cards | NVIDIA | Tier 1 | Phase 1 source carried forward | 2026-07-12 in Phase 1; referenced on 2026-07-13 | NVIDIA RTX 3090 FE implementation context | https://www.nvidia.com/en-us/geforce/graphics-cards/30-series/rtx-3090/ | Phase 1 FE envelope and connector context | Source rechecked in Phase 2 as S-P2-11 | Supports trace continuity |
| S-P1-RTX-02 | ROG Strix GeForce RTX 3090 OC Edition 24GB - Tech Specs | ASUS ROG | Tier 1 | Phase 1 source carried forward | 2026-07-12 in Phase 1; referenced on 2026-07-13 | ASUS ROG Strix RTX 3090 representative implementation | https://rog.asus.com/graphics-cards/graphics-cards/rog-strix/rog-strix-rtx3090-o24g-gaming-model/spec/ | Phase 1 3x8 connector envelope | Source rechecked in Phase 2 as S-P2-12 | Supports trace continuity |

Manufacturer documentation is distinguished from independent testing. No independent testing source is treated as direct micro blAIne validation in this artifact.

## 29. Phase 2 Conclusion

Phase 2 identifies defensible candidate parts and implementation paths for CPU cooling, chassis airflow, GPU support, PSU-native RTX 3090 power cabling, fan-control/hub hardware, and thermal-interface posture.

Individual component suitability remains separate from combined-path suitability.

The clearest documentation-level integration evidence in this phase is the PSU-01 native cable path for representative FE, 2x8, and 3x8 RTX 3090 implementations, and the Path C CH-03 integrated airflow/GPU-support branch. Those findings do not create final approval.

Path A remains held for a GPU-support research gap with MB-01 microATX/CH-01.

Path B remains conditionally preserved.

Path C remains conditionally preserved, with the PSU-02 branch held for cable-topology research.

No final micro blAIne configuration is approved.

## 30. Next Research Phase

Recommended next phase:

Phase 3 — memory, storage, networking, and supporting architecture candidate research

Phase 3 must revisit cooler clearance, M.2 access, storage thermals, fan-control needs, lane sharing, network posture, and serviceability after exact memory/storage/network candidates are researched.

## 31. Candidate-Only And Non-Authorization Statement

This artifact is internal candidate research only.

It is not a final parts manifest, final bill of materials, purchase list, pricing artifact, procurement plan, hardware sales artifact, installation plan, setup plan, support plan, warranty commitment, performance guarantee, model compatibility guarantee, production deployment authorization, or Build Offering activation.

No named candidate is finally selected.

No hardware purchasing is authorized.

No hardware sales are authorized.

No Build Offering activation is authorized.
