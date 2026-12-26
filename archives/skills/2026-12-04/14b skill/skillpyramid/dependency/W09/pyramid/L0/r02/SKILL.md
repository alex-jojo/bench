---
name: dependency-w09-r02
description: |
  Provisional Skill: Form Core When Required Output Is Missing
---

### Provisional Skill: Form Core When Required Output Is Missing

**Supported Rule**:  
If the required output `output:form_core` is not present in the starting stock, the `form_core` processing step must be executed to produce it. This was confirmed in the trajectory, where `output:treat_core` was present initially but `output:form_core` was missing, necessitating the `form_core` operation.

**Applicability**:  
- **Observed Case**: The trajectory shows that when `output:form_core` was not in starting_stock, executing `form_core` completed the required output and allowed successful submission via `finish_work_order`.  
- **Untested Possibilities**: Other workflows (e.g., reusing `output:form_core` from prior steps or alternative processing chains) are not ruled out by this evidence.  
- **Unresolved Cases**: The trajectory does not test whether `form_core` is redundant if the output is already present, nor does it confirm dependencies between `form_core` and other tools (e.g., `treat_core`).  

**Constraints**:  
- A single example cannot establish an "always" rule. This skill applies only to scenarios mirroring the observed conditions.  
- Repeating `form_core` after completion would scrap the workpiece, per the "single-use processing" rule.  

**Preserved Alternatives**:  
- The order of independent operations (e.g., `inspect` before/after `form_core`) may vary.  
- Other tools (e.g., `tune_unit`, `package_unit`) are unrelated to this specific target and need not be considered here.
