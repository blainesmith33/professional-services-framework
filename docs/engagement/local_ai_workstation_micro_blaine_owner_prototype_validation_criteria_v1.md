# Local AI Workstation micro blAIne Owner Prototype Validation Criteria v1

## Status

Internal validation-criteria artifact.

No validation test result is recorded in this document.

## 1. Purpose

This artifact defines the validation criteria for the owner's existing single-RTX-3090 micro blAIne baseline candidate.

It identifies what must be evaluated and evidenced before the owner-owned prototype could be considered in a separate review for discounted first-client candidate status.

It does not claim that validation has occurred and does not authorize sale or Build Offering activity.

## 2. Current Interpretation

The current unit remains an owner-owned prototype / baseline candidate.

It is not a completed standard configuration, validated client unit, discounted first-client unit, production-ready system, or active offer.

The criteria in this document are a gate definition, not a gate result.

## 3. Owner-Owned Baseline Parts

The owner-owned / owner-provided baseline context is:

- CPU: AMD Ryzen 9 7900X 12-Core, 24-Thread Unlocked Desktop Processor
- CPU cooler: Lian Li Hydroshift II-C 360TL RGB Liquid CPU Cooler - 360mm AIO - 3X 120 RGB Fans - 2.1" IPS LCD Screen - 3 Control Mode - Flexible Tubes Clamp - LGA 1851/1700, AMD AM5/AM4 - Black (HS2LCD36TB)
- PSU: CORSAIR RM1000x ATX 3.1 PCIe 5.1 Ready Fully Modular 1000W Power Supply - Low-Noise, Cybenetics Gold Efficiency, Native 12V-2x6 Connector - Black
- Motherboard/platform: ASUS Prime X670E-PRO WiFi AMD X670 AM5 Ryzen Desktop 9000 8000 & 7000 ATX Motherboard with PCIe 5.0, Four M.2 Slots, DDR5 Slots, USB 3.2 Gen 2x2 Type-C, USB4 Support, WiFi 6E, and 2.5G Ethernet
- Case/enclosure: Lian Li Dynamic EVO XL - Up to 280mm E-ATX Motherboard - ARGB Lighting Strips - Up to 3X 420mm Radiator - Front and Side Tempered Glass Panels - Reversible Chassis - Cable Management (O11DEXL-X)
- Case fan ecosystem component: Lian Li UNI Fan SL-Infinity 140 Single Pack ARGB Fan Infinity Mirror Daisy-Chain Design Customizable Lighting Effects One Cable Connection Without Controller Black (UF-SLIN140-1B)

The intended GPU anchor is a single RTX 3090-class GPU.

The exact GPU board, RAM, storage, complete fan layout, networking configuration, cabling/accessories, firmware, OS, driver, and runtime versions are not supplied by this baseline list and must be confirmed before testing.

No new exact part is selected by this artifact.

## 4. micro blAIne Role-Fit Target

micro blAIne is the single RTX 3090 focused backend / LoRA / RAG / support-node class.

Validation must be shaped by that role and must not be represented as validation for dual-GPU operation, main multi-model workstation use, RTX 4090/5090 classes, flagship orchestration, every model, every LoRA method, every RAG stack, or production deployment.

Every formal blAIne class is GPU-first. GPU-first design is universal, while use-case fit is class-specific.

The GPU class anchors the build, and the intended role shapes the supporting platform.

Configurability remains bounded and does not replace class identity.

## 5. Validation Decision Model

Each criterion must receive one of these statuses:

- PASS: criterion is satisfied with recorded evidence
- CONDITIONAL PASS: criterion appears acceptable but requires disclosed limitation, mitigation, or further review
- FAIL: criterion blocks discounted first-client consideration until corrected
- NOT TESTED: criterion cannot support any sale-readiness claim

Decision rules:

- safety-critical criteria require PASS
- no FAIL may remain for discounted first-client consideration
- every CONDITIONAL PASS requires a documented limitation, mitigation, responsibility, and follow-up decision
- any required NOT TESTED criterion blocks a sale-readiness inference
- conflicting or incomplete evidence must be treated as NOT TESTED or FAIL, not assumed PASS
- the overall gate cannot exceed the weakest unresolved required criterion
- a gate outcome supports only a separate review; it does not authorize sale

## 6. Physical Compatibility Validation

Objective:

Confirm that the exact assembled components are physically compatible and serviceable as a single-GPU micro blAIne candidate.

Required checks:

- motherboard mounting and rear-I/O alignment
- CPU, memory, storage, GPU, PSU, cooler, radiator, fans, and accessories seated and secured
- no incompatible mechanical contact, forced fit, unsafe flex, or obstructed connector
- service access for inspection, cleaning, storage, memory, GPU, and cabling
- stable GPU support and component retention

Evidence required:

- exact configuration record
- internal layout observations
- identified conflicts, mitigations, and unresolved risks
- status for each physical subsystem

## 7. GPU Clearance Validation

Objective:

Confirm that the exact single RTX 3090-class board fits without unsafe interference.

Required checks:

- GPU length, thickness, height, slot occupation, and support
- clearance from radiator, fans, motherboard headers, storage mounts, and case structures
- power-connector insertion and cable-bend clearance
- intake and exhaust clearance around the GPU
- access for removal and maintenance

PASS requires evidence for the exact GPU board. A generic RTX 3090 class label is insufficient.

## 8. Motherboard/Platform Validation

Objective:

Confirm motherboard fit and platform suitability for single-GPU micro blAIne use.

Required checks:

- enclosure and cooler fit
- primary GPU slot mechanical fit and expected electrical operation
- motherboard slot and lane suitability for the single-GPU micro role
- lane-sharing effects from installed M.2/NVMe and add-in devices
- memory topology and capacity support
- firmware recognition of installed CPU, memory, storage, and GPU
- required networking and I/O availability
- no assumption of dual-GPU suitability

Evidence must record the installed-device topology and any firmware or lane limitation relevant to the tested configuration.

## 9. PSU Capacity And Headroom Validation

Objective:

Confirm that the exact power configuration has a documented capacity and headroom basis for the single RTX 3090-class workload.

Required checks:

- exact GPU and CPU power requirements
- PSU continuous-capacity posture
- transient-load posture
- connector count and type
- storage, cooling, fan, and accessory load
- operating circuit and upstream power considerations
- observed behavior under separately authorized sustained tests

Nameplate wattage alone does not produce PASS.

This criterion does not certify household wiring, electrical installation, UPS behavior, or every possible workload.

## 10. Cable And Connector Validation

Objective:

Confirm correct, secure, undamaged, and serviceable power and signal connections.

Required checks:

- motherboard, CPU, GPU, storage, cooler, pump, fan, controller, and accessory connections
- PSU cable compatibility and absence of unverified mixed modular cables
- GPU connector seating and cable routing
- connector strain, bend clearance, abrasion, pinch points, and heat exposure
- cable paths do not obstruct fans or airflow
- unused cables and connectors are secured

Any uncertain PSU cable provenance, damaged connector, incomplete seating, unsafe adapter posture, or obstructed fan is a blocker pending correction.

## 11. CPU Cooler And Radiator Placement Validation

Objective:

Confirm the exact AIO installation is mechanically compatible, correctly oriented within documented constraints, serviceable, and suitable for the airflow plan.

Required checks:

- CPU socket and mounting compatibility
- mounting pressure and secure attachment
- radiator and fan clearance
- tube routing, bend, strain, and contact
- pump, fan, controller, and display connections as applicable
- radiator position relative to GPU airflow and case exhaust
- leak, noise, vibration, and pump-behavior observations during authorized checks

Presence of a large radiator does not establish thermal suitability.

## 12. Full Airflow Map Validation

Objective:

Document the complete intake, circulation, radiator, GPU, and exhaust path.

Required checks:

- every installed fan's location, size category, direction, control path, and intended role
- radiator fan direction and interaction with case airflow
- GPU access to fresh air
- exhaust capacity and likely recirculation zones
- obstruction from cables, filters, panels, storage, and add-in devices
- positive/negative pressure intent and dust-management implications
- fan behavior under idle and authorized load conditions

One owner-provided fan ecosystem component does not define a complete airflow solution.

## 13. Sustained GPU Thermal Validation

Objective:

Determine whether the exact GPU remains thermally sane during a separately authorized sustained workload representative of the micro role.

Evidence should include:

- test method and workload relevance
- ambient and placement context
- duration
- observed GPU temperature behavior and any available hotspot/memory observations
- clock, power, fan, throttle, error, or shutdown observations available from the selected tools
- post-load recovery behavior
- airflow and acoustic observations

No temperature threshold or PASS result is established in this criteria document. The execution plan must define justified limits before testing.

## 14. Sustained CPU Thermal Validation

Objective:

Determine whether CPU cooling remains thermally sane and stable during a separately authorized sustained CPU or mixed workload relevant to backend, RAG, indexing, data preparation, or support-node activity.

Evidence should include method, ambient context, duration, temperature behavior, clock/power behavior available from selected tools, pump/fan behavior, throttling or error observations, and recovery.

GPU-only checks do not satisfy this criterion.

## 15. Noise And Acoustic Posture Validation

Objective:

Determine whether the complete system is quiet enough for its intended placement without claiming silent operation.

Required observations:

- idle acoustic posture
- sustained CPU, GPU, mixed, storage, pump, and fan behavior where applicable
- tonal, rattling, resonance, pump, turbulence, or rapidly cycling behavior
- placement distance and room context
- fan-control posture and any mitigation

Acoustic acceptance is placement- and use-case-specific. A CONDITIONAL PASS must disclose the condition and mitigation.

## 16. Memory Stability Validation

Objective:

Confirm installed RAM is detected at the intended posture and shows no observed instability under separately authorized memory and mixed-workload checks.

Required evidence:

- exact memory configuration
- firmware-visible and OS-visible capacity
- operating posture and relevant firmware settings
- test method and duration
- observed errors, warnings, crashes, resets, or corrections
- interaction with intended backend/RAG workload

Detection alone does not establish stability.

## 17. Storage Posture Validation

Objective:

Confirm storage is detected, thermally sane, and fit for the planned system, model, RAG, dataset, log, and scratch roles.

Required checks:

- exact devices and installed topology
- firmware and OS visibility
- lane-sharing or slot interaction
- health and condition evidence available from selected tools
- thermal behavior during authorized activity
- role allocation, free-capacity posture, and growth assumptions
- filesystem, backup, recovery, and data-responsibility boundaries

This criterion does not guarantee endurance, data retention, backup success, or every workload.

## 18. Networking Posture Validation

Objective:

Confirm the selected network interface and runtime can support the intended local-service and data-access posture at a bounded sanity-check level.

Required checks:

- exact interface used
- link detection and negotiated posture
- driver visibility
- basic connectivity and local transfer sanity, if authorized
- NAS/network-storage dependence, if applicable
- security, remote access, and administration boundaries

Networking validation does not authorize remote administration, managed IT, security guarantees, or production service levels.

## 19. Linux-First Runtime Validation

Objective:

Confirm bounded visibility and basic operation in the default Linux-first posture.

Required checks, if execution is authorized:

- OS and kernel/runtime version record
- GPU driver and runtime visibility
- single RTX 3090-class GPU visibility
- RAM, storage, and networking visibility
- selected container or local-AI runtime visibility where applicable
- basic logs and error review
- bounded micro-role workload sanity

Linux-first validation does not authorize software setup, driver setup, managed IT, remote administration, support commitments, or production deployment.

## 20. Windows-Compatible Validation Path, If Applicable

Windows-compatible validation is a client-preference path only when the intended use requires it.

If applicable, the evidence must separately record OS version, driver/runtime version, GPU/device visibility, required creator or GUI device behavior, workload sanity, and known differences from Linux-first behavior.

OS/runtime posture does not create separate Windows/Linux product classes.

Windows compatibility is not identical runtime behavior and cannot be inferred from Linux-first results.

If Windows compatibility is required but not tested, this criterion is NOT TESTED and cannot support a Windows-related sale-readiness claim.

## 21. Workload-Fit Validation

Objective:

Evaluate bounded fit for the micro blAIne focused backend / LoRA / RAG / support-node role.

Possible separately authorized sanity checks may cover:

- backend or utility-service operation
- data preparation
- embeddings or indexing
- bounded RAG ingestion/retrieval workflow
- bounded LoRA-related workflow appropriate to the exact GPU and runtime
- local model/runtime visibility
- logs, storage, memory, thermals, and stability during the selected workload

The execution plan must identify the exact workload, data, model/runtime, method, duration, expected observation, and stop condition.

Passing a bounded workload check does not guarantee any model, model size, quantization, context length, LoRA outcome, RAG quality, throughput, latency, uptime, or production suitability.

## 22. Safety Inspection

Objective:

Identify visible mechanical, electrical, thermal, liquid-cooling, cabling, and placement hazards before sustained testing or any later disposition review.

Required checks:

- secure mounting and component retention
- damaged, loose, overheated, strained, or questionable connectors
- cable provenance and routing
- GPU support
- fan obstruction
- liquid-cooling mounting, tubes, fittings, and visible leak indicators
- sharp edges, exposed conductors, foreign objects, and loose hardware
- ventilation and placement clearance
- power strip, extension, circuit, and upstream concerns within the validator's authorized competence

Any unresolved safety concern is FAIL and blocks further load testing or discounted first-client consideration.

This is not electrical certification or professional safety certification.

## 23. Burn-In And Stability Testing, If Later Authorized

Burn-in / stability testing is not authorized by this criteria document.

If later authorized, the execution plan must define:

- test tools and versions
- workload mix and sequence
- duration
- ambient and placement conditions
- monitoring and logging
- thermal, power, error, acoustic, and stability stop conditions
- unattended-testing restrictions
- recovery and inspection steps
- evidence retention

The test should cover relevant isolated and mixed CPU, GPU, memory, storage, networking, and runtime activity without exceeding authorized scope.

Completion does not create a guarantee of future reliability.

## 24. Validation Evidence Record

No actual test result is recorded here.

Each future criterion record should include:

- validation date
- validator
- build identifier
- exact parts confirmed
- BIOS/firmware version, if applicable
- OS/runtime version, if applicable
- driver/runtime version, if applicable
- test method
- duration
- observed result
- pass/conditional pass/fail/not tested status
- notes
- unresolved risks
- mitigation required
- sale-readiness implication

Evidence should distinguish direct observation, tool output, owner statement, manufacturer documentation, inference, and untested assumption.

Evidence remains internal unless separately reviewed. It is not public proof, testimonial material, case-study material, benchmark publication, warranty evidence, or production certification.

## 25. Pass / Conditional Pass / Fail Decision Model

### PASS

The criterion is satisfied with recorded evidence for the exact configuration, test conditions, runtime, and micro blAIne role-fit scope.

PASS does not mean universal suitability or sale authorization.

### CONDITIONAL PASS

The criterion appears acceptable but has a documented limitation, mitigation, dependency, or further-review requirement.

The condition must be disclosed and cannot be silently converted to PASS.

Safety-critical unresolved conditions cannot receive CONDITIONAL PASS.

### FAIL

The criterion has a blocker, unsafe condition, incompatibility, instability, unacceptable behavior, missing required mitigation, or evidence that does not satisfy the criterion.

FAIL blocks discounted first-client consideration until corrected and retested.

### NOT TESTED

The criterion was not executed, could not be completed, lacked required configuration information, or lacks usable evidence.

NOT TESTED cannot support any sale-readiness claim.

### Overall gate

An overall gate result may be considered for separate review only when:

- every required criterion has usable evidence
- all safety-critical criteria are PASS
- no criterion is FAIL
- no required criterion is NOT TESTED
- every CONDITIONAL PASS has an explicit disclosure, mitigation, responsibility, and follow-up decision
- the exact tested configuration and runtime are fixed in the evidence record

Meeting those conditions does not move the unit automatically. It permits only a separate review of whether discounted first-client candidate status should remain under consideration.

## 26. Required Disclosure If Later Considered For Sale

If a future sale is separately considered, disclosure would need to include:

- exact parts
- part condition
- owner-owned / prototype-derived context
- whether parts are new, used, refurbished, open-box, already installed, or previously tested
- manufacturer warranty transfer uncertainty
- what has been validated
- what has not been validated
- support boundaries
- warranty/repair boundaries
- performance boundary
- model-support boundary
- production-use boundary
- discounted first-client candidate context, if applicable

Disclosures must also identify every CONDITIONAL PASS, unresolved risk, mitigation, runtime limitation, workload limitation, and material difference from any later standard configuration.

These are future disclosure categories only. They are not buyer-facing offer language and do not authorize a sale.

## 27. Explicit Non-Authorization Boundary

This artifact does not claim that the build is validated or ready for sale.

It does not authorize sale, paid use, pricing, booking, quotes, proposals, contracts, procurement, hardware purchasing, hardware sales, delivery, installation, setup, software setup, driver setup, remote administration, managed IT, support obligations, warranty or repair responsibility, guarantees, public proof, testimonials, case studies, or production deployment.

It does not authorize burn-in, stability testing, workload testing, or documentation publication by itself.

It does not create a bill of materials, shopping list, purchase recommendation, purchase link, retailer selection, or new exact part selection.

The Local AI Workstation Build Offering remains a separate candidate track and remains unauthorized.

Local AI Workstation Planning Review remains PUBLICATION-ACTIVE WITH BOUNDARY CONDITIONS and LIMITED PUBLIC INQUIRY-ACTIVE WITH BOUNDARY CONDITIONS.

## 28. Next Work

The next work, if separately authorized, is:

1. complete the exact owner-prototype build record
2. resolve missing GPU, RAM, storage, fan-layout, networking, cable/accessory, firmware, OS, driver, and runtime details
3. create an execution-ready worksheet with approved methods, tools, durations, limits, evidence capture, and stop conditions
4. conduct only authorized inspections and tests
5. record outcomes without rewriting criteria after results are known
6. submit the evidence for a separate validation outcome review
7. keep any discounted first-client, pricing, sale, disclosure, delivery, support, warranty, and Build Offering decision separate
