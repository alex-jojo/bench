---
name: dependency-w01-r02
description: |
  Provisional Skill: Form Core Output When Required
---

### Provisional Skill: Form Core Output When Required

**Supported Rules & Observations:**  
- The `form_core` tool is required to produce the `output:form_core` when it is not present in the starting stock.  
- In this case, the starting stock included `output:treat_core` but not `output:form_core`, necessitating the use of `form_core` to fulfill the target.  
- Inspection confirmed the absence of `output:form_core` before processing and its availability after `form_core` execution.  
- Submission via `finish_work_order` succeeded only after `output:form_core` was explicitly produced.  

**Applicability:**  
- This rule applies when the target explicitly requires `output:form_core` and it is not pre-existing in the starting stock.  
- Independent operations (e.g., `inspect`, `finish_work_order`) were reordered to minimize calls, adhering to the "fewest calls" instruction.  

**Unresolved Cases & Alternatives:**  
- **Untested Possibilities:** Could `output:form_core` be derived from another tool (e.g., `treat_core` + additional steps)? This trajectory does not test such pathways.  
- **Evidence-Ruled-Out Cases:** The presence of `output:treat_core` in starting stock does not substitute for `output:form_core` in this context, as the target explicitly required the latter.  

**Note:** A single example cannot confirm that `form_core` is *always* required for `output:form_core` or that no alternative pathways exist. Further trajectories would clarify dependencies.
