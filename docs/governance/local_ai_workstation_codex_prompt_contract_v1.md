# Local AI Workstation Codex Prompt Contract v1

## Status

Governance prompt-contract artifact.

## 1. Purpose

This contract defines reusable Codex process rules and standing Local AI Workstation / blAIne boundaries for future repository tasks.

Future prompts may reference this contract so they do not need to restate every repository-state gate, file discipline rule, verification rule, boundary condition, and non-authorization condition.

This contract standardizes process and boundaries only.

It does not create service authorization, commercial authorization, final parts approval, or Build Offering activation.

## 2. How Future Prompts Should Reference This Contract

Future Local AI Workstation / blAIne prompts may use this short-form instruction:

Follow docs/governance/local_ai_workstation_codex_prompt_contract_v1.md and create only the requested files.

A future prompt should still name:

- exact requested files
- purpose of the batch
- source documents, if specific source grounding is needed
- required sections or required terms
- whether staging, committing, or pushing is authorized

A reference to this contract does not authorize extra files, existing-file edits, staging, committing, pushing, pricing, procurement, hardware sales, Build Offering activation, or any other boundary change.

## 3. Required Repository-State Gate

Future Codex tasks must begin with:

- git status --short --branch

Future Codex tasks must stop if the tree is not clean unless the task explicitly continues known uncommitted work.

Future Codex tasks must report unexpected uncommitted changes.

Future Codex tasks must not overwrite existing uncommitted work.

When a task depends on a specific prior governance checkpoint, Codex must verify the expected commit, artifact, or governing source before creating new work.

## 4. File-Creation Discipline

Codex must create exactly the requested files.

Codex must not create other files.

Codex must not modify existing files unless explicitly instructed.

If an expected file already exists, Codex must stop and report unless the prompt explicitly authorizes amendment.

Codex must preserve a creation-only batch as creation-only.

## 5. Existing-File Modification Rule

Existing files must not be edited unless the prompt explicitly authorizes modification.

Additive correction artifacts are preferred when correcting prior wording unless direct amendment is explicitly authorized.

Codex must not silently overwrite previous artifacts.

Codex must treat uncommitted existing-file changes as user work unless the prompt explicitly identifies them as part of the requested task.

## 6. Batch Execution Rule

Codex must create coherent batches as requested.

Codex must not drift into adjacent tasks.

Codex must not add extra artifacts because they seem useful.

Codex must not split a requested batch into one-file-at-a-time work unless explicitly instructed.

Codex must preserve the requested batch boundary even when related future work is obvious.

## 7. Source-Context Rule

Codex must use the source documents named in the task.

Codex must not invent new authorization state.

Codex must preserve the latest governing state from committed repository artifacts.

If source documents conflict, Codex must report the conflict rather than resolving it silently.

If a task depends on current product specifications, standards, laws, prices, availability, or other time-sensitive facts, Codex must verify those facts from appropriate current sources before relying on them.

## 8. Verification Rule

Future batches should verify:

- expected files exist
- required sections exist
- required terms and boundaries exist
- prohibited commercial or authorization language is absent as active offer language
- git status contains only expected files
- no existing files changed unless explicitly authorized

Verification should be compact, specific, and tied to the requested batch.

Verification must not hide failed checks.

## 9. False-Positive Verifier Handling Rule

If a grep/check fails because prohibited terms appear only inside negative boundary language, Codex must report it.

Codex must correct the verifier assumption if needed.

Codex must not edit content solely to satisfy a brittle exact phrase check when the semantic boundary is already correct.

Codex must rerun a semantic check.

Codex must explain clearly whether content changed or only the verifier changed.

Negative boundary language is allowed when it preserves non-authorization conditions.

## 10. Commit/Push Rule

Codex must not stage, commit, or push unless explicitly instructed.

When instructed to commit, Codex must stage only specified files.

When instructed to commit, Codex must show status before staging.

When instructed to commit, Codex must show status after staging.

When instructed to commit, Codex must show status after commit.

Codex must push only when explicitly requested.

After a requested push, Codex must show remote confirmation.

After a requested push, Codex must show recent commits.

## 11. Summary-Output Rule

Codex must summarize created files.

Codex must summarize verification result.

Codex must state whether files were modified, staged, committed, or pushed.

Codex must state current git status.

Codex must not bury failures or verifier corrections.

Codex summaries should be concise and terminal-state oriented.

## 12. Standing Local AI Workstation Design Principles

Every formal blAIne build is GPU-first.

GPU-first design is universal across the formal classes.

Use-case fit is class-specific.

The GPU class anchors the build.

Supporting architecture is shaped around intended role.

Do not frame the line as good / better / best.

Do not frame the line as generic customizable PCs.

Do not frame the line as unrestricted custom builds.

Frame the line as GPU-first, role-fit local AI compute nodes with bounded configurability.

Standard parts should be selected because they satisfy workstation requirements, not because they are already owned.

## 13. Standing Formal blAIne Classes

- micro blAIne: single RTX 3090
- mini blAIne: dual RTX 3090
- prime blAIne: single RTX 4090
- pro blAIne: dual RTX 4090
- core blAIne: single RTX 5090
- blAIne: dual RTX 5090

## 14. Standing Role-Fit Map

- micro blAIne: focused backend / LoRA / RAG / support node
- mini blAIne: main inference / multi-model local AI workstation
- prime blAIne: premium single-GPU developer workstation
- pro blAIne: high-performance dual-GPU AI workstation
- core blAIne: high-end single-GPU command workstation
- blAIne: flagship orchestration / infrastructure node

## 15. Standing Runtime Posture

Linux-first is default.

Windows-compatible is a client-preference validation path.

OS/runtime posture does not create separate Windows/Linux product classes.

Windows compatibility is not identical runtime behavior.

## 16. Standing Media Workload Modifier Rule

Image, video, audio, creator, capture, streaming, 3D, Unreal, Blender, NAS/network-storage, and large media-library workflows are workload modifiers that may affect:

- motherboard/platform selection
- PCIe slot layout
- PCIe lane behavior
- M.2/NVMe count
- storage topology
- USB4/high-speed external I/O
- Thunderbolt-class workflow needs, if later reviewed
- capture card support
- audio interface support
- high-speed networking
- acoustic posture
- physical expansion clearance
- Windows-dependent creator workflow needs

Media modifiers do not replace GPU-first design.

Media modifiers shape the supporting platform around the GPU-first class anchor and intended role-fit use case.

## 17. Standing Bounded Configurability Rule

Configurability applies to supporting architecture categories, not to replacing class identity.

Configurable support categories may include:

- storage capacity/posture
- storage layout
- RAM posture
- networking posture
- enclosure/placement constraints
- cooling/acoustic posture
- OS/runtime posture
- validation depth, if later authorized

Not all requested configurations are necessarily available, compatible, validated, appropriate, or offerable.

## 18. Standing Non-Authorization Boundary

Unless a future prompt explicitly authorizes a boundary change, preserve that:

- Local AI Workstation Planning Review remains PUBLICATION-ACTIVE WITH BOUNDARY CONDITIONS
- Local AI Workstation Planning Review remains LIMITED PUBLIC INQUIRY-ACTIVE WITH BOUNDARY CONDITIONS
- Local AI Workstation Build Offering remains a separate candidate track
- Build Offering remains unauthorized
- paid use remains unauthorized
- pricing remains unauthorized
- booking remains unauthorized
- quotes remain unauthorized
- proposals remain unauthorized
- contracts remain unauthorized
- procurement remains unauthorized
- hardware purchasing remains unauthorized
- hardware sales remain unauthorized
- delivery remains unauthorized
- installation remains unauthorized
- setup remains unauthorized
- software setup remains unauthorized
- driver setup remains unauthorized
- remote administration remains unauthorized
- managed IT remains unauthorized
- support obligations remain unauthorized
- warranty and repair responsibility remain unauthorized
- guarantees remain unauthorized
- public proof, testimonials, and case studies remain unauthorized
- production deployment remains unauthorized

These boundaries must be preserved as active non-authorization conditions, not converted into offers, claims, or commitments.

## 19. Candidate Parts Manifest Drafting Boundary

Candidate-parts manifest drafting is authorized in current repo history by:

b196d5166437ed2e2c92570bacf48d8b4e88ea55 Authorize blAIne candidate parts manifest drafting

Future exact parts may be researched and proposed only as:

- candidates
- internal design work
- not final offers
- not purchase recommendations
- not pricing
- not procurement
- not sales language
- not Build Offering activation

Candidate-parts manifest drafting does not select final parts, approve purchase, establish compatibility, complete validation, or create a client-facing offer.

## 20. Build Offering Boundary

Build Offering remains unauthorized.

Build Offering remains a separate candidate track.

Candidate parts manifest drafting does not activate the Build Offering.

Any future Build Offering activation requires separate explicit governance authorization.

No Codex prompt may infer Build Offering activation from candidate-parts work, public planning-review use, inquiry handling, or this prompt contract.

## 21. Future Prompt Short-Form Examples

Example A:

Follow docs/governance/local_ai_workstation_codex_prompt_contract_v1.md.
Create exactly these three files:
- [path 1]
- [path 2]
- [path 3]
Purpose: [purpose].
Source docs: [sources].
Required sections: [sections].
Do not stage, commit, or push.

Example B:

Follow docs/governance/local_ai_workstation_codex_prompt_contract_v1.md.
Verify the existing batch at:
- [path 1]
- [path 2]
- [path 3]
If verification passes, stage only those files, commit with message "[message]", push main, and confirm remote.

Example C:

Follow docs/governance/local_ai_workstation_codex_prompt_contract_v1.md.
Create the [specific build] candidate parts manifest as candidate-only internal design work.
No pricing, no purchase links, no retailers, no procurement, no sales language, no Build Offering activation.

Example D:

Follow docs/governance/local_ai_workstation_codex_prompt_contract_v1.md.
Create an additive correction artifact for [issue].
Do not modify prior artifacts unless explicitly instructed.
Preserve all standing non-authorization boundaries.

## 22. Contract Update Rule

Update this contract only through a separate explicit governance batch.

Do not silently amend the contract during unrelated tasks.

If future workflow rules change, create a contract review/amendment artifact.

A later prompt may reference this contract for process reuse, but it may not treat that reference as permission to change the contract itself.
