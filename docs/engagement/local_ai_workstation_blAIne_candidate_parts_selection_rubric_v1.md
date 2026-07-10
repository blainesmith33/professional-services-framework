# Local AI Workstation blAIne Candidate Parts Selection Rubric v1

## Status

Internal candidate-selection rubric artifact.

## 1. Purpose

This rubric defines the shared evaluation framework for future candidate-part research and candidate-manifest drafting across the six formal blAIne workstation classes.

It establishes mandatory eligibility gates, weighted evaluation criteria, class-specific interpretation, evidence requirements, uncertainty handling, comparison rules, candidate status outcomes, validation requirements, and boundary conditions.

This rubric defines the decision method before actual candidate parts are named.

## 2. Scope

This rubric applies to future internal candidate assessments for:

- GPU
- CPU
- motherboard/platform
- memory
- storage
- PSU
- cooling
- case/enclosure
- fans/airflow
- cabling/accessories
- networking additions
- OS/runtime posture
- validation notes

It applies to candidate design work only. It does not create final part approval, compatibility proof, validation results, purchase recommendations, pricing, procurement, sales, or Build Offering activation.

## 3. Governing principles

Every formal blAIne build is GPU-first.

The GPU class anchors the build.

Supporting architecture is selected around role fit.

The six classes are not a good / better / best ladder.

The systems are not generic customizable PCs.

The systems are not unrestricted custom builds.

The line is GPU-first, role-fit, and bounded-configurable.

Standard parts must be selected because they satisfy workstation requirements, not because they are already owned.

Linux-first is the default runtime posture.

Windows-compatible is a client-preference validation path.

Windows compatibility does not imply identical runtime behavior.

Candidate evaluation must distinguish candidate quality, evidence confidence, and validation status.

## 4. Formal blAIne classes

| Class | GPU anchor |
| --- | --- |
| micro blAIne | single RTX 3090 |
| mini blAIne | dual RTX 3090 |
| prime blAIne | single RTX 4090 |
| pro blAIne | dual RTX 4090 |
| core blAIne | single RTX 5090 |
| blAIne | dual RTX 5090 |

## 5. Role-fit map

| Class | Role fit |
| --- | --- |
| micro blAIne | focused backend / LoRA / RAG / support node |
| mini blAIne | main inference / multi-model local AI workstation |
| prime blAIne | premium single-GPU developer workstation |
| pro blAIne | high-performance dual-GPU AI workstation |
| core blAIne | high-end single-GPU command workstation |
| blAIne | flagship orchestration / infrastructure node |

## 6. Evaluation model

Candidate evaluation uses a two-stage model.

Stage 1: Mandatory eligibility gates.

Stage 2: Weighted comparative scoring.

A candidate that fails any applicable mandatory gate must not proceed as a normal scored candidate.

A failed gate may produce:

- REJECTED
- CONDITIONAL - ARCHITECTURE CHANGE REQUIRED
- RESEARCH GAP - ELIGIBILITY UNCONFIRMED

Weighted scoring must occur only after the candidate passes all applicable mandatory gates or is explicitly marked as conditionally eligible with the unresolved condition visible.

A weighted score cannot compensate for a failed mandatory gate.

Mandatory gates are pass/fail/unknown.

UNKNOWN is not equivalent to PASS.

Gate applicability may differ by component category and workstation class.

Any exception requires explicit documentation and later validation.

## 7. Mandatory eligibility gates

Each future candidate assessment must evaluate all applicable gates.

| Gate | Requirement |
| --- | --- |
| 1. GPU-class compatibility | The candidate must preserve the applicable class GPU anchor and must not conflict with class identity. |
| 2. Form-factor and physical-fit compatibility | The candidate must fit the intended case, motherboard, slot, connector, cooler, storage, cabling, and service-access context. |
| 3. Required PCIe generation, slot, lane, and bifurcation compatibility | The candidate must support the required PCIe generation, slot placement, electrical lane behavior, and bifurcation behavior where applicable. |
| 4. Dual-GPU spacing and topology compatibility where applicable | Dual-GPU classes must have true two-GPU physical and electrical feasibility, not merely two full-length slots. |
| 5. Electrical compatibility | The candidate must match board, PSU, connector, voltage, cable, power-delivery, and signaling requirements. |
| 6. PSU capacity and connector compatibility | The candidate must preserve sustained-load headroom, transient posture, connector count, connector type, cable routing, and safety posture. |
| 7. Thermal and airflow viability | The candidate must be viable under sustained workstation-class CPU, GPU, storage, and enclosure heat conditions. |
| 8. Memory compatibility and capacity posture | The candidate must align with platform memory support, topology, capacity posture, stability needs, and future expansion where relevant. |
| 9. Storage and expansion compatibility | The candidate must preserve M.2/NVMe, PCIe, SATA, networking, add-in, cable, and physical expansion needs for the class and workload. |
| 10. Linux-first compatibility | The candidate must have defensible Linux-first compatibility posture for the intended runtime and device behavior. |
| 11. Required Windows-compatible path feasibility where applicable | If Windows-compatible workflow support is relevant, the candidate must have a feasible separately validated path. |
| 12. Workload-role suitability | The candidate must serve the class role rather than a generic or prestige configuration. |
| 13. Serviceability and assembly feasibility | The candidate must allow practical assembly, inspection, replacement, cable access, and maintenance. |
| 14. Safety and standards acceptability | The candidate must not introduce unacceptable safety, electrical, cable, thermal, mechanical, or standards risk. |
| 15. Evidence sufficiency | The candidate must have enough current evidence to support the claimed gate result. |
| 16. No known class-identity conflict | The candidate must not turn the build into another class or an unrestricted custom workstation. |
| 17. No known dependency on unsupported assumptions | The candidate must not rely on unverified extrapolation, outdated claims, undocumented compatibility, or hidden dependencies. |

Gate results must be recorded as PASS, FAIL, UNKNOWN, or NOT APPLICABLE with rationale.

UNKNOWN is not equivalent to PASS.

A weighted score cannot compensate for a failed gate.

If a gate is NOT APPLICABLE, the reason must be documented.

If a gate is UNKNOWN, the candidate may be RESEARCH GAP, VALIDATION REQUIRED, or CONDITIONAL only if the unresolved condition remains visible.

## 8. Weighted scoring criteria

Weighted scoring uses a shared 100-point model after mandatory eligibility handling.

| Criterion | Weight |
| --- | ---: |
| 1. Role-fit and architecture alignment | 20 |
| 2. Stability and reliability posture | 15 |
| 3. Linux-first compatibility | 12 |
| 4. Thermal and acoustic suitability | 10 |
| 5. Electrical and power-delivery suitability | 10 |
| 6. Physical integration and serviceability | 8 |
| 7. Expansion and bounded-configurability support | 7 |
| 8. Validation burden and evidence quality | 6 |
| 9. Lifecycle, firmware, and support posture | 5 |
| 10. Supply continuity and replacement posture | 4 |
| 11. Windows-compatible workflow feasibility | 3 |
| Total | 100 |

Weights are shared defaults.

Class-specific interpretation changes how criteria are applied.

Weights must not be silently changed inside a candidate manifest.

Any future weight change requires a rubric amendment.

Price is not a scoring criterion in this version.

Retailer availability is not authorization to purchase.

Popularity, appearance, novelty, benchmark headlines, and brand prestige are not substitutes for role fit.

Weighted points must be calculated proportionally:

criterion points = criterion weight x score / 5

Scores must not imply precision beyond the available evidence.

## 9. Scoring scale

Use a five-level normalized score for each weighted criterion:

| Score | Meaning |
| ---: | --- |
| 5 | Strongly satisfies the requirement with high-confidence evidence. |
| 4 | Satisfies the requirement with manageable limitations. |
| 3 | Acceptable but includes meaningful tradeoffs or validation needs. |
| 2 | Weak fit with significant tradeoffs or unresolved concerns. |
| 1 | Poor fit but not automatically disqualified by a mandatory gate. |
| 0 | Does not satisfy the criterion or evidence is insufficient for a defensible score. |

Score rationale must be recorded at the criterion level.

Scoring is comparative support for internal design review, not final approval.

## 10. Evidence-confidence scale

Evidence confidence must be recorded separately from the weighted score.

| Confidence | Meaning |
| --- | --- |
| HIGH | Supported by authoritative technical documentation, validated platform documentation, or direct controlled testing. |
| MODERATE | Supported by multiple credible sources but not yet directly validated in the intended configuration. |
| LOW | Based on incomplete, indirect, anecdotal, or potentially outdated evidence. |
| UNKNOWN | Insufficient evidence to make a supportable claim. |

The rubric distinguishes:

- candidate quality
- evidence confidence
- validation status

A high candidate score with low evidence confidence must remain visibly provisional.

Documentation compatibility is not direct validation.

Manufacturer claims must be distinguished from independent validation.

## 11. Candidate status outcomes

Future candidate records may use these statuses:

| Status | Meaning |
| --- | --- |
| ELIGIBLE CANDIDATE | Passed applicable eligibility gates or has documented conditional eligibility and may remain in internal comparison. |
| PREFERRED CANDIDATE | Currently favored for continued internal review within the stated class, role, evidence, and validation boundary. |
| ALTERNATE CANDIDATE | Plausible secondary candidate that may be better for a different modifier, supply condition, validation result, or risk posture. |
| CONDITIONAL CANDIDATE | Plausible only if explicit unresolved conditions, dependencies, mitigations, or architecture changes are resolved. |
| RESEARCH GAP | Evidence is insufficient to make a supportable eligibility, scoring, or status claim. |
| REJECTED | Failed a mandatory gate or has a decisive documented conflict with requirements or risk posture. |
| SUPERSEDED | Replaced by later research, rubric revision, source update, validation result, or candidate decision while preserving prior history. |
| VALIDATION REQUIRED | Cannot advance without direct testing or exact-configuration validation. |

PREFERRED does not mean finally approved.

ALTERNATE does not mean inferior in every use case.

CONDITIONAL requires explicit unresolved conditions.

RESEARCH GAP means the current evidence is insufficient.

REJECTED must record the failed gate or decisive reason.

SUPERSEDED preserves prior decision history.

VALIDATION REQUIRED identifies a candidate that cannot advance without direct testing.

## 12. Comparison rules

Compare candidates within the same component category and intended class context.

Do not compare components as though all classes have identical requirements.

Do not select solely from total score.

Review gate results, criterion-level scores, evidence confidence, unresolved risks, and validation burden.

Preserve minority tradeoffs when one candidate serves a specific workload modifier better.

Use ties or near-ties when evidence does not support a decisive ranking.

Do not create false certainty from small numerical differences.

Record why a lower-scoring candidate may remain as an alternate.

Do not use a premium price, flagship label, or newer generation as proof of superiority.

Do not treat candidate comparison as a good / better / best product ladder.

## 13. Class-specific interpretation

Each future candidate assessment must identify:

- applicable blAIne class or classes
- intended role
- component category
- applicable mandatory gates
- class-specific constraints
- workload modifiers
- runtime posture
- evidence confidence
- required validation
- known tradeoffs
- candidate status

Class-specific interpretation controls whether a criterion is strong, acceptable, weak, or disqualifying.

A candidate appropriate for one class is not automatically appropriate for another.

## 14. Single-GPU path interpretation

For micro blAIne, prime blAIne, and core blAIne, candidate assessment must account for:

- GPU-first fit without unnecessary dual-GPU platform overhead
- sufficient CPU and memory support for the intended role
- useful expansion without turning the system into an unrestricted custom workstation
- thermals and acoustics appropriate to a single high-power GPU
- storage and networking appropriate to role fit
- serviceability
- workstation stability
- future support-path feasibility

Single-GPU candidates must not inherit a shared platform posture without checking class role, GPU generation, connector behavior, memory, storage, firmware, runtime, cooling, enclosure, and validation needs.

## 15. Dual-GPU path interpretation

For mini blAIne, pro blAIne, and blAIne, candidate assessment must account for:

- true dual-GPU physical compatibility
- motherboard slot layout
- electrical lane allocation
- lane width under the intended configuration
- CPU/platform lane supply
- slot spacing
- card thickness
- airflow obstruction
- PSU sustained-load posture
- connector count and cable routing
- chassis clearance
- cooling-zone interaction
- serviceability
- high-load stability
- circuit and facility implications where applicable
- validation burden
- no assumption that two GPUs fit merely because two full-length slots exist

Dual-GPU candidates require platform, lane, spacing, power, connector, cable, airflow, enclosure, runtime, serviceability, and validation scrutiny before they can be treated as viable.

## 16. Media-workload modifier interpretation

Image, video, audio, creator, capture, streaming, 3D, Unreal, Blender, NAS/network-storage, and large media-library workflows are supporting-platform modifiers.

They may affect:

- motherboard/platform selection
- PCIe slot layout
- PCIe lane behavior
- M.2/NVMe count
- storage topology
- USB4 or high-speed external I/O
- future Thunderbolt-class review needs
- capture-card support
- audio-interface support
- high-speed networking
- acoustic posture
- physical expansion clearance
- Windows-dependent creator workflow needs

They do not replace the GPU-first class anchor.

Media-workload modifiers must be recorded explicitly when they affect candidate eligibility, scoring, validation, or comparison.

## 17. Bounded-configurability interpretation

Candidate evaluation may consider supporting-category variation in:

- storage capacity and posture
- storage layout
- RAM posture
- networking posture
- enclosure and placement constraints
- cooling and acoustic posture
- OS/runtime posture
- validation depth if later authorized

Class identity cannot be replaced through configurability.

Not all requested configurations are available.

Not all combinations are compatible.

Not all combinations are validated.

Not all combinations are appropriate.

Not all combinations are offerable.

Bounded configurability must not become unrestricted custom PC design.

## 18. Linux-first runtime interpretation

Linux-first is the default runtime posture for serious local AI, service, container, RAG, multi-GPU, orchestration, infrastructure, and command-workstation planning.

Linux-first candidate assessment must consider firmware, driver, device visibility, GPU visibility, storage, networking, containers, monitoring, workload behavior, thermal/power observation tooling, and class-specific runtime needs.

Linux-first compatibility is not a guarantee for every workload, application, peripheral, model, performance level, or production use.

Linux-first compatibility claims must be supported by evidence and later validation where required.

## 19. Windows-compatible validation interpretation

Windows-compatible is a client-preference validation path.

Windows-compatible posture may be relevant for desktop, creator, GUI-heavy, capture, audio, hybrid, or Windows-dependent workflows.

Windows compatibility does not imply identical runtime behavior to Linux-first posture.

Windows-compatible behavior must not be inferred from Linux-first behavior.

Linux-first behavior must not be inferred from Windows behavior.

Windows-compatible workflow feasibility receives a shared default weight of 3 points because it is relevant but secondary to the Linux-first workstation posture unless a workload modifier makes it a gating concern.

## 20. Supply and lifecycle interpretation

Candidate evaluation must consider:

- model lifecycle posture
- firmware maturity
- revision stability
- replacement-path feasibility
- vendor documentation quality
- known revision variance
- expected continuity
- risk of silent component substitution
- whether a candidate requires an unstable or obscure dependency

Candidate evaluation must not include:

- current pricing
- retailer recommendations
- purchase links
- shopping instructions
- procurement recommendations

Supply and lifecycle notes may identify risk categories without creating sourcing or purchase guidance.

## 21. Validation-depth requirements

Future candidate records must identify applicable validation tiers:

- DOCUMENTATION REVIEW REQUIRED
- CONFIGURATION REVIEW REQUIRED
- BENCH VALIDATION REQUIRED
- THERMAL VALIDATION REQUIRED
- LOAD/STABILITY VALIDATION REQUIRED
- LINUX VALIDATION REQUIRED
- WINDOWS-COMPATIBILITY VALIDATION REQUIRED
- DUAL-GPU TOPOLOGY VALIDATION REQUIRED
- STORAGE/NETWORK WORKFLOW VALIDATION REQUIRED
- CLIENT-SPECIFIC VALIDATION REQUIRED

Validation requirements are not guarantees.

Validation requirements do not authorize deployment.

Validation requirements do not authorize setup, support, warranty, production use, or sale-readiness.

Passing documentation review does not equal direct validation.

## 22. Uncertainty and research-gap handling

Unknowns must remain explicit.

Conflicting source claims must be recorded.

Outdated evidence must be marked.

Manufacturer claims must be distinguished from independent validation.

Assumptions must be labeled.

Unsupported extrapolation is prohibited.

UNKNOWN must not be silently converted into PASS.

Scores must not create false precision.

Unresolved eligibility questions block normal advancement.

If evidence is insufficient, use RESEARCH GAP, VALIDATION REQUIRED, CONDITIONAL CANDIDATE, or REJECTED as appropriate rather than inventing certainty.

## 23. Candidate record requirements

Each future candidate record must include:

- candidate identifier
- manufacturer
- model
- hardware revision if relevant
- component category
- applicable blAIne class or classes
- intended role fit
- mandatory-gate results
- weighted criterion scores
- weighted total
- evidence-confidence rating
- source summary
- known conflicts
- known limitations
- workload modifiers
- validation requirements
- candidate status
- rationale
- rejection or conditional reason where applicable
- date reviewed
- rubric version
- explicit candidate-only boundary statement

The explicit candidate-only boundary statement must state that the record is for internal design review only, is not final approval, includes no price or purchase authorization, and does not activate the Build Offering.

## 24. Candidate manifest usage rules

Future manifests must use this rubric.

Manifests may record multiple candidates per component category.

Manifests must not collapse candidate, preferred, validated, and approved into one state.

Manifests must preserve unresolved questions.

Manifests must not present candidates as final offers.

Manifests must not include active pricing, retailer links, procurement instructions, sales claims, or Build Offering activation.

Actual final-part approval requires separate future governance authorization.

## 25. Prohibited selection shortcuts

Future candidate decisions must not use these shortcuts:

- selecting solely by brand preference
- selecting solely by benchmark rank
- selecting solely by newest generation
- selecting solely by highest specification
- selecting solely by ownership status
- selecting solely by popularity
- selecting solely by aesthetics
- selecting solely by current availability
- selecting solely by lowest or highest price
- assuming consumer-gaming suitability equals workstation suitability
- assuming motherboard slot count equals usable GPU topology
- assuming Windows compatibility proves Linux compatibility
- assuming Linux support guarantees identical Windows behavior
- treating marketing claims as validation
- treating absence of reported failure as evidence of reliability

## 26. Decision traceability requirements

Every future candidate decision must preserve:

- governing requirements
- evidence used
- gate results
- score rationale
- uncertainty
- validation requirements
- decision status
- later changes
- supersession history
- reviewer or process identity where applicable

Traceability must make later reassessment possible when sources, firmware, lifecycle status, validation results, workload modifiers, or rubric versions change.

## 27. Standing non-authorization boundary

This rubric preserves all standing Local AI Workstation boundaries from the Codex prompt contract.

This rubric does not authorize:

- final part approval
- paid use
- pricing
- booking
- quotes
- proposals
- contracts
- procurement
- hardware purchasing
- hardware sales
- Build Offering activation
- delivery
- installation
- setup
- software setup
- driver setup
- remote administration
- managed IT
- support obligations
- warranty or repair responsibility
- guarantees
- testimonials, public proof, or case studies
- production deployment

Candidate research remains internal design work only.

No sale is authorized.

## 28. Future rubric revision rule

Revise the rubric only through a separate explicit governance batch.

Do not silently alter weights, gates, statuses, or evidence standards inside candidate manifests.

Candidate manifests must identify the rubric version used.

Later rubric revisions must preserve decision history and identify whether prior candidates require reassessment.
