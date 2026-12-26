---
name: dependency-w06-r02
description: |
  Provisional Skill: Form Core Output When Required
---

### Provisional Skill: Form Core Output When Required

**Supported Rules & Observations**  
- **Observation**: The target `output:form_core` was not present in the starting stock but was required. The `form_core` tool was executed, producing the needed output, which enabled successful submission via `finish_work_order`.  
- **Applicability**: When the target output is explicitly named in the work order and not present in the starting stock, the corresponding processing tool (e.g., `form_core`) must be executed to generate it.  

**Untested Possibilities vs. Ruled-Out Cases**  
- **Ruled Out**: The scenario where `output:form_core` could be achieved without executing `form_core` (e.g., via a different tool or pre-existing stock) is invalidated here, as submission failed before `form_core` was run and succeeded afterward.  
- **Untested**: Whether alternative paths (e.g., combining `treat_core` with other tools) could generate `output:form_core` remains unexplored. This instance does not confirm or deny such dependencies.  

**Reservations**  
- A single example cannot establish that `form_core` is *always* required for this target. Other instances might involve different starting conditions or dependencies.  
- The role of `inspect` in confirming output availability before submission is critical but does not alter the necessity of processing steps.  

**Action Guidance**  
If the target output is not in starting stock, execute the corresponding processing tool (e.g., `form_core`) and confirm availability via `inspect` before submission.
