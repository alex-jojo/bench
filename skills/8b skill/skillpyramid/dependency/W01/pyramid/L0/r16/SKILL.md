---
name: dependency-w01-r16
description: |
  Provisional Skill: Tuning-Station Output Prerequisites
---

### Provisional Skill: Tuning-Station Output Prerequisites

**Supported Rules:**  
To produce the `output:tune_unit` (tuning-station output), the following must be completed:  
1. **`assemble_unit`** must be successfully executed.  
2. **All other required inputs** (not explicitly listed in tool descriptions) must be fulfilled, including potential dependencies like calibration or packaging steps.  

**Applicability:**  
This rule applies to work orders targeting `output:tune_unit` where the starting stock includes `output:form_core` and `output:treat_core` but excludes intermediate steps like `calibrate_bench` or `package_unit`.  

**Unresolved Cases:**  
- The exact prerequisites for `tune_unit` are not fully observed, as the failure in this case could stem from missing steps beyond `assemble_unit`.  
- The role of `calibrate_bench` or `package_unit` in enabling `tune_unit` remains untested.  

**Observations:**  
- The trajectory failed at step 4 when attempting `tune_unit` despite completing `assemble_unit`, indicating a missing prerequisite.  
- The terminal cause (`missing_processing_prerequisite`) rules out the possibility of running `tune_unit` without unobserved dependencies.  

**Alternative Explanations:**  
- The failure might be due to unmet calibration requirements (e.g., `calibrate_bench`).  
- The `assemble_unit` output may require additional processing (e.g., `tune_unit` itself) to satisfy its own prerequisites.  

**Caveat:**  
This skill is provisional and cannot establish an "always" or "never" rule. Further evidence is required to confirm or refute untested dependencies.
