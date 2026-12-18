---
name: dependency-w02-r16
description: |
  Provisional Skill: Tuning-Station Output Dependency
---

### Provisional Skill: Tuning-Station Output Dependency  
**Supported Rules**:  
- The `tune_unit` tool requires the `assemble_unit` output as a prerequisite to execute successfully.  
- The `assemble_unit` output must be generated before attempting `tune_unit`, as evidenced by the failure in step 4 when `tune_unit` was called without it.  

**Observations**:  
- The trajectory failed at step 4 when `tune_unit` was attempted, citing a `missing_processing_prerequisite`.  
- At step 3, the available outputs included `output:form_core`, `output:calibrate_bench`, `output:shape_joint`, `output:treat_core`, and `output:activate_joint` (from starting stock).  
- The `assemble_unit` output was not present in available_outputs at step 4, indicating it was not processed.  

**Unresolved Cases**:  
- While the failure suggests `assemble_unit` is a prerequisite, the evidence does not definitively confirm this. Other untested possibilities (e.g., `package_unit` or `calibrate_bench` dependencies) remain plausible but are not ruled out by this single example.  
- The `tune_unit` acceptance rule may require additional outputs not observed here, such as intermediate steps or external inputs.  

**Applicability**:  
This rule applies to work orders targeting `output:tune_unit` where `assemble_unit` has not been processed. Independent operations like `calibrate_bench` or `form_core` can be reordered but must not precede `assemble_unit` if it is a prerequisite.  

**Caveat**:  
A single failure does not establish an "always" rule. Further testing is required to confirm `assemble_unit` as the sole or necessary prerequisite for `tune_unit`.
