# Local AI Workstation micro blAIne Phase 2 Provisional Path Integration Matrix v1

## 1. Purpose

This artifact records the additive Phase 2 integration matrix for the three committed micro blAIne provisional architecture paths.

It maps Phase 2 thermal, mechanical, airflow, GPU-support, PSU-native power-cabling, fan-control, thermal-interface, serviceability, and unresolved Phase 3 dependencies against the Phase 1 CPU, motherboard, chassis, PSU, and RTX 3090 implementation context.

## 2. Status

Internal candidate-research matrix.

No Phase 1 artifact is modified.

No final whole-build selection is made.

## 3. Governing Artifacts

- docs/governance/local_ai_workstation_codex_prompt_contract_v1.md
- docs/engagement/local_ai_workstation_blAIne_candidate_parts_selection_rubric_v1.md
- docs/engagement/local_ai_workstation_micro_blaine_candidate_manifest_research_protocol_v1.md
- docs/engagement/local_ai_workstation_micro_blaine_formal_constraints_record_v1.md
- docs/engagement/local_ai_workstation_micro_blaine_platform_critical_candidate_research_v1.md
- docs/engagement/local_ai_workstation_micro_blaine_phase_2_thermal_mechanical_power_candidate_research_v1.md
- docs/governance/local_ai_workstation_micro_blaine_phase_2_integration_research_claim_boundary_v1.md

## 4. Integration Method

This matrix does not rescore or amend Phase 1. It adds Phase 2 integration findings to the Phase 1 provisional paths.

The matrix distinguishes:

- individual component suitability
- path-specific suitability
- documentation-level compatibility
- unresolved conditions
- direct validation requirements
- Phase 3 dependencies

Documentation-level compatibility is not direct validation.

## 5. Phase 1 Path Summary

Path A: Provisional Service-Oriented Path. Phase 1 combination: CPU-01 AMD Ryzen 9 7900; MB-01 ASRock Rack B650D4U-2L2T/BCM; CH-01 Fractal Design Meshify 2; PSU-01 Seasonic VERTEX GX-1000; RTX 3090 implementation constrained by reviewed FE and ASUS partner envelopes.

Path B: Provisional Expansion-Oriented Path. Phase 1 combination: CPU-01 AMD Ryzen 9 7900 or CPU-03 AMD Ryzen 7 9700X; MB-02 ASUS ProArt X870E-CREATOR WIFI; CH-01 Fractal Design Meshify 2 or CH-02 Corsair 5000D AIRFLOW; PSU-01 Seasonic VERTEX GX-1000; RTX 3090 implementation constrained by reviewed FE and ASUS partner envelopes.

Path C: Provisional Airflow-Sensitive Path. Phase 1 combination: CPU-03 AMD Ryzen 7 9700X or CPU-01 AMD Ryzen 9 7900; MB-02 ASUS ProArt X870E-CREATOR WIFI or MB-03 ASUS PRIME X670E-PRO WIFI; CH-03 Fractal Design Torrent; PSU-01 Seasonic VERTEX GX-1000 or PSU-02 be quiet! Straight Power 12 1200W; RTX 3090 implementation constrained by reviewed FE and ASUS partner envelopes.

## 6. Integration-State Vocabulary

Permitted integration states:

- COMPATIBLE AT DOCUMENTATION LEVEL
- CONDITIONALLY COMPATIBLE
- INCOMPATIBLE
- UNKNOWN
- VALIDATION REQUIRED
- NOT APPLICABLE

Documentation-level compatibility is not direct validation.

Path dispositions may be:

- PRESERVE FOR PHASE 3
- PRESERVE CONDITIONALLY
- HOLD FOR RESEARCH GAP
- EXCLUDE FROM CURRENT MICRO BLAINE PATH

This artifact does not use APPROVED, FINAL, SALE READY, BUILD READY, or PRODUCTION READY.

## 7. Path A Integration Matrix

Path A: Provisional Service-Oriented Path.

| Integration item | Phase 2 mapping | Integration state | Additive finding |
| --- | --- | --- | --- |
| CPU candidate | CPU-01 AMD Ryzen 9 7900 | COMPATIBLE AT DOCUMENTATION LEVEL | Lower default-TDP CPU aligns with air-cooling-first posture. |
| Motherboard candidate | MB-01 ASRock Rack B650D4U-2L2T/BCM | CONDITIONALLY COMPATIBLE | Phase 1 UNKNOWN thermal/Linux/Windows-compatible gates remain. |
| Chassis candidate | CH-01 Fractal Design Meshify 2 Black Solid | COMPATIBLE AT DOCUMENTATION LEVEL | Large clearance and fan flexibility remain useful; exact fan plan unresolved. |
| PSU candidate | PSU-01 Seasonic VERTEX GX-1000 ATX 3.1 | COMPATIBLE AT DOCUMENTATION LEVEL | PWR-01 supports FE, 2x8, and 3x8 representative RTX 3090 patterns by official cable table. |
| Representative RTX 3090 envelope | NVIDIA FE and ASUS ROG Strix examples | VALIDATION REQUIRED | FE 12-pin adapter and 3x8 partner patterns must remain distinct. |
| CPU-cooling candidates | CC-01 primary serviceable air candidate; CC-02/CC-03 conditional | CONDITIONALLY COMPATIBLE | CC-01 is easiest; large dual towers depend on RAM and service clearance. |
| Fan/airflow candidates | AF-02 and AF-03 supplementation only if fan plan requires them | CONDITIONALLY COMPATIBLE | Included chassis fans are not assumed adequate; replacement is not assumed required. |
| GPU-support candidate | No documentation-level Path A support candidate established; GS-02 not advanced for mATX | UNKNOWN | MB-01 microATX creates a GPU-support research gap. |
| Power-cabling implementation | PWR-01 Seasonic native PCIe 8/6-pin implementation | COMPATIBLE AT DOCUMENTATION LEVEL | Dedicated cable posture recorded; exact shipped cable set and routing require validation. |
| Fan-control or hub requirement | FH-02 Noctua NA-FH1 only if header/current/cable routing requires it | VALIDATION REQUIRED | Hub should not be added unless motherboard-header count or current limits require it. |
| Thermal-interface posture | TIM-01 optional service standard; included cooler paste may be sufficient | COMPATIBLE AT DOCUMENTATION LEVEL | No liquid metal or contact-frame modifications. |
| Major mechanical dependencies | RAM height, GPU support, GPU power bend space, service order | UNKNOWN | Memory and exact RTX 3090 remain unresolved. |
| Major thermal dependencies | CPU/GPU combined load, GPU memory temperature, fan orientation | VALIDATION REQUIRED | No direct thermal validation performed. |
| Major electrical dependencies | PSU native cables, fan header current, SATA power if hub used | VALIDATION REQUIRED | No cable substitution allowed. |
| Serviceability risks | GPU support gap, DIMM/M.2 access, cable inspection, filter cleaning | CONDITIONALLY COMPATIBLE | Fits on paper but service path is not yet proven. |
| Unresolved Phase 3 dependencies | Memory, storage, networking, M.2 thermals, lane plan | UNKNOWN | Phase 3 required. |
| Required validation | Configuration, bench, thermal, acoustic, load/stability, Linux, client-specific | VALIDATION REQUIRED | Documentation-level only. |
| Provisional disposition | HOLD FOR RESEARCH GAP | HOLD FOR RESEARCH GAP | Path A is not excluded, but the mATX GPU-support gap must be resolved before ordinary advancement. |

## 8. Path B Integration Matrix

Path B: Provisional Expansion-Oriented Path.

| Integration item | Phase 2 mapping | Integration state | Additive finding |
| --- | --- | --- | --- |
| CPU candidate | CPU-01 AMD Ryzen 9 7900 or CPU-03 AMD Ryzen 7 9700X | COMPATIBLE AT DOCUMENTATION LEVEL | Both align with air-cooling-first posture better than CPU-02. |
| Motherboard candidate | MB-02 ASUS ProArt X870E-CREATOR WIFI | CONDITIONALLY COMPATIBLE | Phase 1 Linux-first and thermal gates remain UNKNOWN. |
| Chassis candidate | CH-01 Meshify 2 or CH-02 Corsair 5000D AIRFLOW | CONDITIONALLY COMPATIBLE | CH-02 has useful integrated PWM repeater; CH-01 remains flexible. |
| PSU candidate | PSU-01 Seasonic VERTEX GX-1000 | COMPATIBLE AT DOCUMENTATION LEVEL | PWR-01 supports representative RTX 3090 cable patterns by documentation. |
| Representative RTX 3090 envelope | FE, 2x8 partner, and 3x8 partner patterns | VALIDATION REQUIRED | Exact card dimensions and connector location must be selected later. |
| CPU-cooling candidates | CC-01 compatible; CC-02/CC-03 conditional | CONDITIONALLY COMPATIBLE | CH-02's 170 mm CPU-cooler limit makes 168 mm dual towers narrow-margin candidates. |
| Fan/airflow candidates | AF-02, AF-03, and CH-02 included AirGuide path | CONDITIONALLY COMPATIBLE | Final fan count and pressure balance remain open. |
| GPU-support candidate | GS-02 Lian Li GB-001X for ATX paths | CONDITIONALLY COMPATIBLE | ATX/E-ATX support documented; exact standoff/header/contact compatibility unknown. |
| Power-cabling implementation | PWR-01 Seasonic native PCIe 8/6-pin implementation | COMPATIBLE AT DOCUMENTATION LEVEL | One dedicated native cable per 8-pin input remains default. |
| Fan-control or hub requirement | FH-01 for CH-02; FH-02 if CH-01/header limits require powered hub | CONDITIONALLY COMPATIBLE | FH-01 current behavior and tach reporting require manual/configuration review. |
| Thermal-interface posture | TIM-01 or included cooler paste | COMPATIBLE AT DOCUMENTATION LEVEL | No performance guarantee from TIM choice. |
| Major mechanical dependencies | dual-tower cooler height, RAM height, GPU support, side-panel cable bend | VALIDATION REQUIRED | Nominal fit is not mechanical validation. |
| Major thermal dependencies | front/side/top/rear airflow, M.2 heat, GPU memory temperature | VALIDATION REQUIRED | Phase 3 storage and M.2 population can change thermal behavior. |
| Major electrical dependencies | fan header current, hub power, GPU cables, CPU EPS cables | VALIDATION REQUIRED | No direct load validation performed. |
| Serviceability risks | large cooler with RTX 3090, M.2 access, USB4/network device validation | CONDITIONALLY COMPATIBLE | Expansion benefits increase validation burden. |
| Unresolved Phase 3 dependencies | memory QVL, storage lane plan, high-speed networking need, M.2 thermals | UNKNOWN | Phase 3 required. |
| Required validation | Configuration, bench, thermal, acoustic, load/stability, Linux, storage/network workflow later | VALIDATION REQUIRED | Documentation-level only. |
| Provisional disposition | PRESERVE CONDITIONALLY | PRESERVE CONDITIONALLY | Path B remains viable only if Linux/device, fan, memory, storage, and mechanical conditions are resolved. |

## 9. Path C Integration Matrix

Path C: Provisional Airflow-Sensitive Path.

| Integration item | Phase 2 mapping | Integration state | Additive finding |
| --- | --- | --- | --- |
| CPU candidate | CPU-03 AMD Ryzen 7 9700X or CPU-01 AMD Ryzen 9 7900 | COMPATIBLE AT DOCUMENTATION LEVEL | Efficient CPU options align with airflow-sensitive RTX 3090 posture. |
| Motherboard candidate | MB-02 or MB-03 | CONDITIONALLY COMPATIBLE | Phase 1 Linux-first and thermal UNKNOWN gates remain. |
| Chassis candidate | CH-03 Fractal Design Torrent Black Solid | COMPATIBLE AT DOCUMENTATION LEVEL | Integrated front/bottom airflow and GPU support are strong documentation-level Phase 2 findings. |
| PSU candidate | PSU-01 or PSU-02 | CONDITIONALLY COMPATIBLE | PSU-01 branch is documentation-level compatible; PSU-02 branch is held for 3x8 cable-topology research. |
| Representative RTX 3090 envelope | FE and ASUS Strix examples | VALIDATION REQUIRED | Exact card, cable bend, and support contact point remain unresolved. |
| CPU-cooling candidates | CC-01, CC-02, CC-03 | CONDITIONALLY COMPATIBLE | CH-03 has strong cooler height margin; RAM and service access still determine final fit. |
| Fan/airflow candidates | AF-01 integrated Torrent airflow package; AF-02/AF-03 only if replacement is justified | COMPATIBLE AT DOCUMENTATION LEVEL | Fan count does not prove thermal viability; direct validation still required. |
| GPU-support candidate | GS-01 integrated Torrent GPU support bracket | COMPATIBLE AT DOCUMENTATION LEVEL | Integrated support avoids third-party fit uncertainty but requires contact and transport validation. |
| Power-cabling implementation | PWR-01 compatible; PWR-02 research gap for 3x8 | CONDITIONALLY COMPATIBLE | PSU-02 does not yet prove default dedicated-cable posture for 3x8 RTX 3090. |
| Fan-control or hub requirement | FH-02 only if header/current plan requires it | VALIDATION REQUIRED | Integrated fans still require current and control review. |
| Thermal-interface posture | TIM-01 or included cooler paste | COMPATIBLE AT DOCUMENTATION LEVEL | No liquid metal; no unsupported mounting modifications. |
| Major mechanical dependencies | top-PSU cable routing, bottom fans, GPU support, side-panel bend | VALIDATION REQUIRED | CH-03 layout changes service order versus CH-01/CH-02. |
| Major thermal dependencies | bottom intake, GPU memory temperature, CPU cooler exhaust, PSU zone | VALIDATION REQUIRED | No exact micro blAIne load validation. |
| Major electrical dependencies | native PSU cable set, fan header/hub current, SATA hub power if used | VALIDATION REQUIRED | Cable inspection is mandatory before advancement. |
| Serviceability risks | top PSU routing, bottom fan access, GPU removal with support bracket | CONDITIONALLY COMPATIBLE | Strong airflow path still needs service checks. |
| Unresolved Phase 3 dependencies | memory height, storage layout, M.2 thermals, networking, Linux devices | UNKNOWN | Phase 3 required. |
| Required validation | Configuration, bench, thermal, acoustic, load/stability, Linux, client-specific | VALIDATION REQUIRED | Documentation-level only. |
| Provisional disposition | PRESERVE CONDITIONALLY | PRESERVE CONDITIONALLY | Path C has the clearest documentation-level integration evidence with PSU-01, but not final approval; PSU-02 branch is held. |

## 10. Cross-Path Candidate Comparison

| Candidate or implementation | Path A | Path B | Path C | Cross-path finding |
| --- | --- | --- | --- | --- |
| CC-01 Noctua NH-U12A chromax.black | CONDITIONALLY COMPATIBLE | CONDITIONALLY COMPATIBLE | CONDITIONALLY COMPATIBLE | Most serviceable CPU-cooling candidate; still depends on Phase 3 memory and direct thermals. |
| CC-02 Noctua NH-D15 G2 LBC | CONDITIONALLY COMPATIBLE | CONDITIONALLY COMPATIBLE | CONDITIONALLY COMPATIBLE | Strong air-cooling headroom; largest clearance/service burden. |
| CC-03 be quiet! Dark Rock Pro 5 | CONDITIONALLY COMPATIBLE | CONDITIONALLY COMPATIBLE | CONDITIONALLY COMPATIBLE | Plausible dual-tower alternative; narrow CH-02 height margin. |
| AF-01 Torrent integrated airflow package | NOT APPLICABLE | NOT APPLICABLE | COMPATIBLE AT DOCUMENTATION LEVEL | Path C-specific integrated airflow path. |
| AF-02 Noctua NF-A14x25 G2 PWM | CONDITIONALLY COMPATIBLE | CONDITIONALLY COMPATIBLE | CONDITIONALLY COMPATIBLE | Useful only where fan plan and mount count justify it. |
| AF-03 Noctua NF-A12x25 G2 PWM | CONDITIONALLY COMPATIBLE | CONDITIONALLY COMPATIBLE | CONDITIONALLY COMPATIBLE | Useful for rear/top/side positions; not proof replacement is required. |
| GS-01 Torrent integrated GPU support | NOT APPLICABLE | NOT APPLICABLE | COMPATIBLE AT DOCUMENTATION LEVEL | Best documented GPU-support candidate, but Path C only. |
| GS-02 Lian Li GB-001X | UNKNOWN | CONDITIONALLY COMPATIBLE | CONDITIONALLY COMPATIBLE | ATX/E-ATX support documented; mATX Path A not established. |
| PWR-01 Seasonic native PCIe implementation | COMPATIBLE AT DOCUMENTATION LEVEL | COMPATIBLE AT DOCUMENTATION LEVEL | COMPATIBLE AT DOCUMENTATION LEVEL | Best documented RTX 3090 cable posture in Phase 2. |
| PWR-02 be quiet! BN517 native cable implementation | UNKNOWN | UNKNOWN | CONDITIONALLY COMPATIBLE | Held for exact cable-topology research before 3x8 RTX 3090 advancement. |
| FH-01 Corsair 5000D PWM repeater | NOT APPLICABLE | CONDITIONALLY COMPATIBLE | NOT APPLICABLE | CH-02-specific integrated fan-control path. |
| FH-02 Noctua NA-FH1 | VALIDATION REQUIRED | VALIDATION REQUIRED | VALIDATION REQUIRED | Use only if header/current/cable routing requires powered hub. |
| TIM-01 Noctua NT-H2 | COMPATIBLE AT DOCUMENTATION LEVEL | COMPATIBLE AT DOCUMENTATION LEVEL | COMPATIBLE AT DOCUMENTATION LEVEL | Serviceable non-liquid-metal TIM posture; not a performance guarantee. |

## 11. Path-Specific Thermal Findings

Path A thermal finding: CH-01 flexibility is useful, but there is no complete fan plan and no direct combined-load evidence. CC-01 is the lowest mechanical/thermal-risk cooler candidate for CPU-01. GPU heat and storage thermals remain unresolved.

Path B thermal finding: CH-02 with integrated PWM repeater can support a deliberate fan plan, but the exact fan count, current limits, pressure balance, and M.2/storage heat remain Phase 3/validation work. CH-01 branch remains flexible but less integrated.

Path C thermal finding: CH-03 integrated front/bottom airflow has the clearest documentation-level thermal posture found in Phase 2. It still requires direct CPU-only, GPU-only, combined-load, GPU memory temperature, and acoustic validation.

## 12. Path-Specific Mechanical Findings

Path A mechanical finding: CPU cooler fit is plausible, PSU-01 routing is plausible, but the mATX GPU-support gap prevents ordinary advancement.

Path B mechanical finding: ATX board layout supports GS-02 research, but CH-02 side-panel GPU cable bend and 168 mm dual-tower cooler margin require physical configuration review.

Path C mechanical finding: CH-03 has strong GPU and cooler clearance documentation and integrated GPU support, but top-PSU cable routing and bottom-fan service access require inspection.

## 13. Path-Specific Power-Cabling Findings

Path A power-cabling finding: PSU-01/PWR-01 is documentation-level compatible for FE and 3x8 RTX 3090 patterns with one dedicated native cable per GPU 8-pin input.

Path B power-cabling finding: PSU-01/PWR-01 remains the coherent documentation-level cabling path. CH-02 side-panel and cable-management closure still need direct validation.

Path C power-cabling finding: PSU-01/PWR-01 is documentation-level compatible. PSU-02/PWR-02 is not advanced for a 3x8 RTX 3090 under the default dedicated-cable posture until exact cable topology is verified.

The RTX 3090 FE 12-pin connector is not 12VHPWR and is not 12V-2x6. The FE adapter path must use the RTX 3090 FE implementation documented for that card, not a generic modern 16-pin GPU cable path.

## 14. Path-Specific Serviceability Findings

Path A serviceability finding: service-oriented board features remain attractive, but a GPU-support research gap and future storage/memory access questions hold the path.

Path B serviceability finding: expansion-oriented features increase future service and validation burden. Large air coolers and RTX 3090 cards may complicate M.2, DIMM, and header access.

Path C serviceability finding: airflow and integrated GPU support are favorable, but top PSU, bottom intake fans, support bracket adjustment, and cable inspection may create a specific service order.

## 15. Path-Specific Unresolved Dependencies

Path A unresolved dependencies:

- mATX-compatible documented GPU support
- memory height and QVL
- storage topology and thermal behavior
- MB-01 Linux NIC/IPMI/fan-control validation
- exact RTX 3090 implementation

Path B unresolved dependencies:

- exact CPU selection between CPU-01 and CPU-03
- MB-02 Linux 10GbE/Wi-Fi/USB4 validation
- memory height and QVL
- storage lane plan and M.2 thermals
- fan-current and PWM repeater behavior
- exact RTX 3090 implementation

Path C unresolved dependencies:

- exact motherboard selection between MB-02 and MB-03
- PSU branch selection and PSU-02 cable topology if retained
- memory height and QVL
- storage layout and M.2 thermals
- Linux integrated-device validation
- exact RTX 3090 implementation

## 16. Path Disposition Summary

| Path | Disposition | Reason |
| --- | --- | --- |
| Path A: Provisional Service-Oriented Path | HOLD FOR RESEARCH GAP | CPU cooling and PSU-01 cabling are plausible, but no documentation-level mATX-compatible GPU-support path was established for MB-01/CH-01. |
| Path B: Provisional Expansion-Oriented Path | PRESERVE CONDITIONALLY | Phase 2 supports PSU-01 cabling, fan-control options, and ATX GPU support conditionally; Linux, memory, storage, and exact mechanical validation remain open. |
| Path C: Provisional Airflow-Sensitive Path | PRESERVE CONDITIONALLY | CH-03 integrated airflow and support plus PSU-01 cabling are strong documentation-level findings; PSU-02 branch and Phase 3 dependencies remain conditional. |

No path is approved, final, sale ready, build ready, or production ready.

## 17. Requirements Carried Into Phase 3

Phase 3 must research memory, storage, networking, and supporting architecture candidates while preserving these Phase 2 integration requirements:

- memory height must be checked against CC-01, CC-02, and CC-03
- DIMM access must be checked with CPU cooler and RTX 3090 installed
- M.2 locations and heat sinks must be checked against GPU and CPU cooler service access
- storage thermal behavior must be added to the airflow model
- SATA devices and fan hubs must be included in PSU cable planning
- fan-header count and current limits must be matched to fan count
- Linux device behavior must be validated for motherboard network, Wi-Fi, USB4, sensors, and fan control
- PWR-01 remains the documentation-level native cable implementation with the fewest unresolved cable-count conditions in this phase
- PWR-02 requires exact cable-topology resolution before any 3x8 RTX 3090 path can advance
- RTX 3090 FE 12-pin, PCIe 8-pin, 12VHPWR, and 12V-2x6 connector systems must remain distinct
- direct thermal, acoustic, load/stability, service, cable, and transport validation remain required later

## 18. Non-Authorization Boundary

This matrix is not a final parts manifest.

It is not a final bill of materials.

It is not a purchase list.

It is not procurement.

It is not hardware purchasing authorization.

It is not hardware sales authorization.

It is not Build Offering activation.

Documentation-level compatibility is not direct validation.

An integration-path disposition is not final approval.

PRESERVE FOR PHASE 3 is not final approval.

PRESERVE CONDITIONALLY is not final approval.

HOLD FOR RESEARCH GAP is not rejection of the formal micro blAIne class.

Final-part approval requires separate explicit governance authorization.
