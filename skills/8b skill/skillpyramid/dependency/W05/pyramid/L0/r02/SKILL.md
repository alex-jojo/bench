---
name: dependency-w05-r02
description: |
  Provisional Skill: Formed Core Production
---

### Provisional Skill: Formed Core Production  
**Supported Rules**:  
1. **Direct Processing**: If the target output (`output:form_core`) is not in the starting stock, execute the `form_core` tool to produce it.  
2. **Inspection Verification**: Confirm the availability of required outputs (e.g., `output:treat_core` in starting stock) via `inspect` before processing.  
3. **Submission**: Use `finish_work_order` for local orders requiring the target output once all prerequisites are met.  

**Observations**:  
- The starting stock included `output:treat_core` but not `output:form_core`, necessitating the `form_core` step.  
- Post-processing, `inspect` confirmed both `output:form_core` and `output:treat_core` were available.  
- The correct submission tool (`finish_work_order`) was used, aligning with the local order’s target.  

**Untested Possibility**:  
- Could `form_core` be executed without `output:treat_core`? The evidence rules this out, as the starting stock explicitly includes `output:treat_core` as a prerequisite.  

**Alternative Explanations**:  
- If `output:treat_core` were absent, additional steps (e.g., `treat_core`) might be required, but this case does not test that scenario.  
- The `inspect` steps ensure no redundant processing, preserving resource efficiency.  

**Applicability**: Valid for work orders requiring `output:form_core` with `output:treat_core` in starting stock.
