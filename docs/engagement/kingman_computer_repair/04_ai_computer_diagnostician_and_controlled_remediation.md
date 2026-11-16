# AI Computer Diagnostician
## Intelligent Diagnostics and Controlled Remediation

### Executive overview

The AI Computer Diagnostician is a proposed computer-repair diagnostic capability designed to help technicians understand a computer's condition, identify likely causes of problems, and prepare clear, evidence-based recommendations.

It is intended to connect to a target computer, collect relevant system and hardware information, analyze that evidence with AI assistance and technical references, and produce a structured diagnostic report. The report should distinguish confirmed findings from possible causes, identify what additional testing may be needed, and separate work that can be performed by an approved tool from work that requires a technician.

The system is also intended to support controlled remediation. Rather than allowing an AI model to make changes simply because it recommends them, the platform checks each proposed operation against defined capabilities, business policy, and the required human approvals. Only the specifically approved work may proceed.

The broader operational foundation is the **Deterministic AI Operations Platform (DAIOP)**. DAIOP is designed to govern consequential technical operations by separating AI analysis from authorization and execution.

Its central principle is:

**AI proposes. Humans authorize. Governance executes.**

### What the diagnostician is intended to do

The diagnostic capability is designed to follow a repeatable workflow.

1. **Connect to the target computer.** Establish an appropriately authorized diagnostic session with the customer's system.
2. **Collect evidence.** Gather relevant hardware, operating-system, driver, software, configuration, health, and event information.
3. **Interpret findings.** Use AI analysis, technical references, and available repair history to identify issues and plausible causes.
4. **Assess confidence and gaps.** Distinguish what the evidence confirms from what it merely suggests, and identify tests or technician inspection needed to resolve uncertainty.
5. **Prepare a report.** Present findings, likely causes, evidence, recommended next steps, and which actions may be performed by tools versus a technician.
6. **Obtain authorization.** Secure the required customer consent and business approvals for specific operations.
7. **Perform approved work.** Execute only operations that pass the capability, policy, and authorization checks.
8. **Verify and document.** Repeat relevant checks, compare before-and-after results, record the outcome, and identify anything that remains unresolved.

The diagnostic report is an important deliverable even when no automated remediation is appropriate.

### What evidence could be examined

The exact evidence depends on the target computer, available diagnostic interfaces, operating system, and the permissions granted for the session.

Potential evidence sources include:

- **Hardware inventory:** motherboard, processor, memory, graphics adapter, storage devices, network adapters, and connected peripherals.
- **Device and driver status:** device errors, hardware identifiers, driver versions, compatibility, and available vendor updates.
- **Storage health:** device status, available health indicators, SMART information where supported, and relevant storage errors.
- **Memory and stability:** available memory diagnostics, reported errors, crashes, and instability indicators.
- **Thermal and power behavior:** supported temperature, fan, power, and throttling information.
- **Operating-system condition:** system logs, update state, service status, configuration, and relevant error reports.
- **Software condition:** application failures, dependencies, version conflicts, and configuration problems.
- **Network condition:** adapter status, connectivity, configuration, and relevant error evidence.
- **Repair history:** prior findings, completed work, known recurring issues, and validated shop procedures when available.

Not every computer exposes every measurement. Some tests require a reboot, elevated permissions, manufacturer utilities, external equipment, or direct physical inspection. The system must report unavailable evidence rather than imply that a test was completed.

### Diagnosis is not the same as proof of hardware failure

A diagnostic system should not turn a symptom into a definitive hardware-failure claim without sufficient evidence.

For example, memory-related errors may be associated with defective RAM, a motherboard problem, incorrect configuration, overheating, unstable settings, or another underlying issue. A software scan may identify the symptom and narrow the possibilities, but additional testing may be necessary to determine the actual cause.

The report should distinguish among:

- **Confirmed finding:** directly supported by reliable evidence or a completed test.
- **Likely cause:** supported by evidence but not yet conclusively verified.
- **Possible cause:** plausible and worth investigating, but with limited supporting evidence.
- **Unresolved condition:** the available evidence is insufficient to identify the cause.
- **Recommended confirmation:** a specific test or inspection that could confirm or rule out a suspected cause.

This distinction protects the customer from unnecessary part replacement and helps the technician focus on the next useful test.

### The diagnostic report

The intended report is designed for both technical review and customer understanding.

It may include:

**System overview**
- Computer identity and relevant hardware configuration.
- Operating-system and software context.
- Diagnostic session date and scope.
- Tests performed and evidence sources available.

**Findings**
- Detected errors and abnormal conditions.
- Outdated or incompatible drivers where established.
- Storage, memory, thermal, stability, or configuration concerns where supported.
- Relevant software and operating-system issues.

**Assessment**
- Likely causes and alternative explanations.
- Evidence supporting each finding.
- Confidence or uncertainty.
- Missing evidence and limitations.
- Recommended confirmation tests.

**Proposed work**
- Actions a diagnostic or remediation tool may be able to perform.
- Tasks requiring technician inspection or hands-on repair.
- Potential hardware replacement or additional testing.
- Risks, dependencies, and expected consequences.
- Required customer and business approvals.

The report should not imply that a recommendation has been approved or that a repair has been completed.

### Customer, technician, and owner authorization

A repair business has more than one authority relationship. The customer controls consent for work on their computer, while the business controls what its employees and tools are permitted to do.

Those authority domains must remain separate.

**Customer view**

The customer should be able to review the findings in understandable language, see the proposed work and relevant cost or scope information supplied by the business, and approve or decline specific operations. Approval should identify the computer and the work being authorized; it should not become blanket permission for unrelated future actions.

**Technician view**

The technician should be able to review the full diagnostic evidence, inspect the AI's assessment, add professional findings, recommend additional tests, and perform actions allowed by their assigned role.

A technician may be permitted to run diagnostics or perform routine approved software work while being unable to authorize a costly or high-impact repair.

**Owner or management view**

The owner or an authorized manager should be able to review work that exceeds the technician's authority or triggers a business policy. Examples could include expensive component replacement, work above a defined cost threshold, or actions with significant data, warranty, or business risk.

**Separate approval requirements**

Where both customer consent and business authorization are required, both must be satisfied before execution. One does not substitute for the other.

For example:

1. The diagnostician identifies a suspected motherboard fault and recommends further confirmation.
2. The technician reviews the evidence and determines whether additional testing is warranted.
3. If a motherboard replacement is proposed, the customer receives the scope and cost for approval.
4. The system checks whether the business requires owner or manager approval for that work.
5. The operation remains blocked until every required approval is recorded.
6. Only the approved scope may proceed.

The final interface could provide distinct customer, technician, and owner views within one application or through separate applications. The interface design is not yet fixed; the essential requirement is that each role receives only the authority assigned to it.

### Approval must be specific and traceable

An approval should be bound to a particular operation, target computer, and defined scope.

If the proposed work changes materially—for example, the system moves from installing a driver to changing firmware, replacing a component, or altering a different part of the system—the previous approval should not silently carry forward.

The intended audit record should preserve:

- who approved or declined the operation;
- the role and authority under which the decision was made;
- what exact work was presented;
- which computer and scope the approval covered;
- when the decision occurred;
- which policy and capability versions applied;
- what was actually executed;
- and the resulting verification and outcome.

This creates a defensible record of the transition from diagnosis to authorized work.

### Controlled remediation

The AI may recommend a corrective action, but the model itself is not the execution authority.

The broader DAIOP platform is designed to place deterministic controls around AI analysis. Its intended operational sequence is:

1. Evidence is collected and preserved with its provenance.
2. AI analyzes the evidence and proposes a structured action plan.
3. Proposed actions are resolved against a registered capability set.
4. Parameters and target compatibility are validated.
5. Business policy determines whether the operation is permitted and which approvals are required.
6. Required customer and business authorization is recorded.
7. The controlled executor performs only the approved operation.
8. Results and failures are recorded in an auditable run record.
9. Relevant tests are repeated to verify the outcome.

The platform is designed to reject arbitrary model-generated commands, unregistered operations, policy bypass, implicit blanket approval, and unsupported action when required evidence or validation is missing.

A technically valid operation is not automatically a permitted operation. A recommendation is not an approval. An approval is not proof that execution succeeded.

### Examples of possible remediation

Subject to implementation, capability support, policy, and required approval, the system could eventually support operations such as:

- Installing or updating a verified compatible driver.
- Applying an approved operating-system or software configuration correction.
- Disabling or correcting a problematic service or startup item.
- Running a defined repair or verification utility.
- Applying a documented software fix.
- Collecting additional diagnostic evidence after a change.

Other work—such as replacing RAM, a motherboard, a power supply, or a storage device—requires physical inspection and technician work. The system may help identify evidence and prepare recommendations, but it should not represent physical replacement as an automated software action.

Even software remediation can carry risk. Driver changes, firmware updates, registry changes, disk operations, and operating-system repairs require appropriate compatibility checks, backups or recovery planning where applicable, explicit authorization, and post-action verification.

### Verification and repair history

The process should not end when a command reports success.

After an approved operation, the system should repeat relevant diagnostic checks, compare the new evidence with the original findings, determine whether the expected condition changed, and record any remaining symptoms or failures.

The resulting record should distinguish:

- operation attempted;
- operation completed or failed;
- verification performed;
- observed before-and-after differences;
- whether the original issue appears resolved;
- remaining uncertainty;
- and any recommended follow-up.

Over time, validated repair records could provide useful internal knowledge for future diagnostics. Prior repair history should be treated as evidence with context, not as an automatic rule that every similar symptom has the same cause.

### DAIOP: the operational foundation

The AI Computer Diagnostician is a diagnostic and remediation application concept. DAIOP is the broader platform intended to govern the operations that such an application may request.

DAIOP is an active research and development project. Its repository documents an early working diagnostic vertical slice, a formal governance architecture, a capability-registry foundation, policy and approval contracts, and partial execution and audit infrastructure.

The complete platform is not production-ready. Deterministic execution, fully bound run artifacts, replay verification, cross-platform validation, infrastructure drift detection, and remote execution controls remain incomplete or planned. The diagnostic evidence subsystem also requires further formalization and validation.

Accordingly, the workflow described here is the intended business-facing design, not a claim that a complete customer application, technician portal, owner approval interface, Windows diagnostic collector, or safe automated remediation suite is already available.

### Potential value to a computer repair business

When developed and integrated appropriately, this approach could help a repair business:

- Produce more consistent diagnostic reports.
- Give technicians a structured starting point for investigating problems.
- Separate confirmed faults from suspected causes.
- Reduce time spent searching for technical references and repeating routine checks.
- Present customers with clearer explanations and proposed work.
- Apply consistent approval requirements across staff and repair types.
- Reduce the risk of unauthorized changes.
- Preserve a traceable record of customer consent, business authorization, actions, and results.
- Build a reusable history of validated repair knowledge.

These are intended benefits. Actual results would depend on diagnostic coverage, hardware and operating-system support, integration with shop procedures, validation, staff training, and safe deployment.

### Summary

The AI Computer Diagnostician is intended to make computer diagnostics more systematic, evidence-based, and understandable while providing a controlled path from findings to approved remediation.

It should help answer four separate questions:

1. What does the evidence show?
2. What might be causing the problem, and what would confirm it?
3. What work is recommended, and who must authorize it?
4. What was actually done, and did it resolve the issue?

The guiding boundary is:

**AI analyzes and recommends. Customers consent. Authorized business personnel approve where required. Governed tools execute. Evidence verifies the result.**
