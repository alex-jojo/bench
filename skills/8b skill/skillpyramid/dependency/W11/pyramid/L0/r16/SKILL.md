---
name: dependency-w11-r16
description: |
  Provisional Skill: **Package Unit Requires Assemble Unit as Prerequisite**
---

### Provisional Skill: **Package Unit Requires Assemble Unit as Prerequisite**

**Supported Rules:**  
- **Product Acceptance Rule for `package_unit`:** Requires `assemble_unit` output to be completed before activation.  
- **Processing Order Dependency:** `assemble_unit` must precede `package_unit` in workflows targeting `package_unit`.  

**Observations Establish:**  
1. The `package_unit` step failed due to a **missing_processing_prerequisite** (terminal cause), indicating an unmet input requirement.  
2. Available outputs before the failed step included `output:form_core`, `output:calibrate_bench`, `output:tune_unit`, and others, but **`assemble_unit` was absent**.  
3. The starting stock already provided `treat_core`, `activate_joint`, and `shape_joint`, but these were not linked to the failure.  

**Distinguished Cases:**  
- **Ruled Out:** The failure was not due to missing `calibrate_bench` or `form_core` (both were available).  
- **Untested Possibility:** The failure could stem from an unobserved input (e.g., `tune_unit` or `assemble_unit`), but the evidence **strongly implicates** `assemble_unit` as the missing prerequisite.  

**Alternative Explanations Preserved:**  
- The `package_unit` might require additional outputs (e.g., `tune_unit` or `calibrate_bench`) not yet tested in this context.  
- The failure could result from an unobserved rule (e.g., resource constraints or order-specific dependencies).  

**Applicability:**  
This skill applies to workflows targeting `package_unit` where `assemble_unit` is not already completed. It does not establish an absolute rule but highlights a **high-likelihood dependency** inferred from the observed failure.
