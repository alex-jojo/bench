---
name: dependency-w05-r17
description: |
  Provisional Skill: Tuning-Station Output Production
---

### Provisional Skill: Tuning-Station Output Production  
**Supported Rules**:  
1. **Dependency Chain**: To produce `output:tune_unit`, the following steps must be completed in sequence:  
   - `form_core` (produces `output:form_core`)  
   - `activate_joint` (produces `output:activate_joint`)  
   - `shape_joint` (produces `output:shape_joint`)  
   - `assemble_unit` (produces `output:assemble_unit`)  
   - **`tune_unit`** (requires all outputs from the above steps and the pre-existing `output:treat_core` from starting stock).  

2. **Prerequisite Validation**: The `tune_unit` tool requires **all** outputs from the prior steps (`form_core`, `activate_joint`, `shape_joint`, `assemble_unit`) and the `output:treat_core` (already present in starting stock).  

**Applicability**:  
- This rule applies to work orders targeting `output:tune_unit` where the starting stock includes `output:treat_core`.  
- Independent operations (e.g., `calibrate_bench`, `package_unit`) are not required for this specific deliverable.  

**Unresolved Cases**:  
- The terminal failure in the trajectory indicates a **missing prerequisite** for `tune_unit`, despite completing all listed dependencies. This could imply:  
  - An unobserved dependency (e.g., an intermediate step like `treat_core` requiring additional processing).  
  - A conflict with resource constraints (e.g., insufficient work units or calls).  
  - A tool-specific rule not captured in the provided descriptions (e.g., `tune_unit` requiring a calibrated fixture from `calibrate_bench`).  

**Alternative Explanations**:  
- The failure might stem from an untested interaction between `assemble_unit` and `tune_unit` (e.g., `assemble_unit` output needing further modification).  
- The `treat_core` from starting stock might require reprocessing (e.g., via `treat_core` tool) before being valid for `tune_unit`.  

**Caveats**:  
- A single trajectory cannot confirm an "always" or "never" rule. Further testing is required to validate dependencies or resolve the unresolved prerequisite.
