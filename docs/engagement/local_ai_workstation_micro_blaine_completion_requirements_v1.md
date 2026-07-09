# Local AI Workstation micro blAIne Completion Requirements v1

## Status

Internal completion-requirements artifact.

No completion result, exact missing-part selection, validation result, or sale-readiness result is recorded here.

## 1. Purpose

This artifact defines what is required to move the owner's partial micro blAIne baseline inventory from incomplete inventory to a complete micro blAIne validation candidate.

It defines the completion gate before validation can occur.

## 2. Current Corrected Status

The current state is PARTIAL INVENTORY.

The owner-owned micro blAIne path remains incomplete.

It is a partial owner-owned baseline inventory / incomplete micro blAIne prototype candidate.

It is not a complete workstation, complete build, completed prototype, validation candidate, validated prototype candidate, sale-ready unit, or discounted first-client candidate.

## 3. Partial Owner-Owned Baseline Inventory

The currently recorded owner-owned / owner-provided parts are:

- CPU: AMD Ryzen 9 7900X 12-Core, 24-Thread Unlocked Desktop Processor
- CPU cooler: Lian Li Hydroshift II-C 360TL RGB Liquid CPU Cooler - 360mm AIO - 3X 120 RGB Fans - 2.1" IPS LCD Screen - 3 Control Mode - Flexible Tubes Clamp - LGA 1851/1700, AMD AM5/AM4 - Black (HS2LCD36TB)
- PSU: CORSAIR RM1000x ATX 3.1 PCIe 5.1 Ready Fully Modular 1000W Power Supply - Low-Noise, Cybenetics Gold Efficiency, Native 12V-2x6 Connector - Black
- Motherboard/platform: ASUS Prime X670E-PRO WiFi AMD X670 AM5 Ryzen Desktop 9000 8000 & 7000 ATX Motherboard with PCIe 5.0, Four M.2 Slots, DDR5 Slots, USB 3.2 Gen 2x2 Type-C, USB4 Support, WiFi 6E, and 2.5G Ethernet
- Case/enclosure: Lian Li Dynamic EVO XL - Up to 280mm E-ATX Motherboard - ARGB Lighting Strips - Up to 3X 420mm Radiator - Front and Side Tempered Glass Panels - Reversible Chassis - Cable Management (O11DEXL-X)
- Case fan ecosystem component: Lian Li UNI Fan SL-Infinity 140 Single Pack ARGB Fan Infinity Mirror Daisy-Chain Design Customizable Lighting Effects One Cable Connection Without Controller Black (UF-SLIN140-1B)

These items are partial baseline context only. They do not constitute a complete parts manifest or establish compatibility, assembly, validation, or sale readiness.

## 4. Missing Required Categories

The missing required categories are:

- GPU
- memory
- storage

The completion gate remains INCOMPLETE until each category is selected under separate authorization, recorded specifically, checked provisionally against the intended configuration, and included in the full manifest.

## 5. Completion Decision Model

Each completion category or required record must receive one of these statuses:

- COMPLETE: required category or record is present, specific, and ready for validation
- INCOMPLETE: required category or record is absent or insufficient
- CONDITIONAL: category exists but has a limitation, dependency, uncertainty, or unresolved compatibility risk
- NOT APPLICABLE: category does not apply to the specific completion item and the reason is recorded

Decision rules:

- all required component categories must be COMPLETE or have a separately accepted CONDITIONAL status before assembly-readiness review
- GPU, memory, and storage cannot be marked NOT APPLICABLE
- a CONDITIONAL status must state the limitation, dependency, risk, mitigation, and next decision
- missing specificity is INCOMPLETE
- the overall completion status cannot exceed the weakest unresolved required category or record
- no status is assigned as an actual completion result by this artifact

## 6. GPU Completion Requirement

The GPU completion record must satisfy these requirements:

- must be a single RTX 3090-class GPU for micro blAIne
- exact GPU model must be recorded later
- condition must be recorded later
- physical dimensions must be recorded later
- power connector requirements must be recorded later
- driver/runtime compatibility posture must be recorded later
- Linux-first compatibility posture must be considered
- Windows-compatible path only applies if relevant

The record should also identify board thickness, slot occupation, cooling design, support needs, power/cable implications, supply provenance, and known compatibility risks.

No exact GPU is selected by this artifact.

## 7. Memory Completion Requirement

The memory completion record must satisfy these requirements:

- memory must be selected for micro blAIne role-fit use
- capacity posture must be recorded later
- speed/timing posture must be recorded later
- kit composition must be recorded later
- motherboard compatibility must be checked later
- stability validation must occur later

The record should distinguish provisional motherboard compatibility from later installed stability evidence.

No exact memory kit is selected by this artifact.

## 8. Storage Completion Requirement

The storage completion record must satisfy these requirements:

- storage must support OS/runtime, models, project/data, and workload needs
- storage topology must be recorded later
- drive count and role assignment must be recorded later
- capacity posture must be recorded later
- interface posture must be recorded later
- thermal posture must be considered later

The record should address system, model, RAG, dataset, project, log, scratch, growth, backup, and recovery roles as applicable without assuming all roles use separate devices.

No exact storage device is selected by this artifact.

## 9. Full Parts Manifest Requirement

A complete validation candidate requires one recorded manifest containing:

- CPU
- CPU cooler
- motherboard/platform
- memory
- storage
- GPU
- PSU
- case/enclosure
- fans/airflow components
- cabling/adapters
- networking additions, if any
- operating system/runtime posture
- firmware/BIOS assumptions, if applicable

The manifest must identify exact intended components, condition/provenance where relevant, substitutions, unresolved compatibility risks, and the build identifier.

A complete manifest does not mean the parts are assembled, compatible, validated, standard-line approved, or authorized for sale.

## 10. Assembly-State Requirement

The assembly state must use one of these definitions:

- PARTIAL INVENTORY: parts are recorded but required categories are missing
- COMPLETE INVENTORY: all required categories are selected and recorded, but not assembled
- ASSEMBLED UNVALIDATED: build is assembled but validation has not been completed
- VALIDATION CANDIDATE: build is assembled and ready for validation criteria execution
- VALIDATED PROTOTYPE CANDIDATE: validation criteria have recorded evidence, but sale-readiness still requires separate review

The current state is PARTIAL INVENTORY.

Moving between states requires a dated record and must not be inferred from purchasing, delivery, partial assembly, boot, or informal testing.

## 11. Pre-Validation Readiness Checklist

Before the state may be reviewed as VALIDATION CANDIDATE:

- [ ] GPU selected and recorded
- [ ] memory selected and recorded
- [ ] storage selected and recorded
- [ ] complete parts manifest recorded
- [ ] assembly state recorded
- [ ] cabling/adapters recorded
- [ ] airflow plan drafted
- [ ] OS/runtime posture recorded
- [ ] validation evidence template or record path identified
- [ ] unresolved risks recorded
- [ ] no sale-readiness claim made

Unchecked items remain incomplete. This checklist is not marked complete by this artifact.

## 12. Completion Evidence Record

A future completion record should contain:

- completion date
- recorder
- build identifier
- assembly state
- exact parts manifest reference
- missing items
- unresolved compatibility risks
- mitigation required
- readiness for validation status
- notes

The record should identify the source of each fact and distinguish direct inspection, owner statement, documentation, inference, and unverified assumption.

These fields are a record structure only. No completion evidence is supplied here.

## 13. Relationship To Validation Criteria

Completion establishes the fixed configuration and assembly state that validation criteria require.

Completion does not establish physical compatibility, stability, thermals, power behavior, acoustics, runtime behavior, workload fit, safety, or a PASS result.

Full validation cannot begin until all completion requirements are satisfied and validation execution is separately authorized.

Linux-first is the default runtime posture.

Windows-compatible is a client-preference validation path.

OS/runtime posture does not create separate Windows/Linux product classes, and Windows compatibility is not identical runtime behavior.

## 14. Relationship To Discounted First-Client Candidate Path

Discounted first-client candidate evaluation remains blocked.

It cannot begin until:

- the inventory is complete
- the complete manifest and assembly state are recorded
- validation is executed under separate authorization
- validation evidence is recorded and reviewed
- required disclosures are prepared
- sale-readiness and commercial boundaries are separately reviewed
- the Build Offering is separately authorized

Neither COMPLETE INVENTORY nor VALIDATION CANDIDATE is a sale-readiness status.

## 15. Explicit Non-Authorization Boundary

This artifact does not select exact new parts.

It does not claim the build is complete.

It does not claim the build is ready for validation.

It does not claim the build is ready for sale.

It does not claim the build is validated.

It does not create actual prices, a bill of materials, a shopping list, purchase links, retailer selections, purchase recommendations, sale language, or buyer-facing offer language.

It does not authorize paid use, pricing, booking, quotes, proposals, contracts, procurement, hardware purchasing, hardware sales, delivery, installation, setup, software setup, driver setup, remote administration, managed IT, support obligations, warranty or repair responsibility, guarantees, public proof, testimonials, case studies, or production deployment.

The Local AI Workstation Build Offering remains a separate candidate track and remains unauthorized.

## 16. Next Work

The next work is a separate authorization decision for exact candidate selection in the GPU, memory, and storage categories.

If authorized, each candidate must be recorded against:

- micro blAIne's single RTX 3090-class anchor
- focused backend / LoRA / RAG / support-node role
- existing platform and enclosure constraints
- standard parts philosophy
- bounded configurability
- Linux-first default and any relevant Windows-compatible path
- physical, power, thermal, firmware, runtime, supply, and validation dependencies

After candidate selection, a complete-manifest review should determine whether the state can move from PARTIAL INVENTORY to COMPLETE INVENTORY.
