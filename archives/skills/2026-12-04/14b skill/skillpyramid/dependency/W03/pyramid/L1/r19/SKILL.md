---
name: dependency-w03-r19
description: |
  Provisional Skill: **Product-luma Assembly Dependency**
---

### Provisional Skill: **Product-luma Assembly Dependency**

**Established Rules from Observations:**
- The work order requires **all outputs in the product-luma acceptance rule** to be completed before submission.  
- The trajectory shows that **treat_core → activate_joint → shape_joint → tune_unit → form_core** were completed, but **finish_work_order** failed with `publication_rejected`.  
- The `new_required_outputs_total` was **5**, but only **4** were completed, indicating a missing prerequisite (likely **assemble_unit** or **package_unit**, as these were not executed).  

**Untested Possibilities:**  
- The missing required output might be **assemble_unit** (needed to combine components) or **package_unit** (final product packaging).  
- Alternative dependencies (e.g., `tune_unit` or `form_core` being insufficiently processed) remain untested, as the failure point is unclear.  

**Evidence-Ruled-Out Cases:**  
- Submitting without **assemble_unit** or **package_unit** is invalid, as the acceptance rule requires all outputs.  
- Repeating steps like `treat_core` or `form_core` would scrap the workpiece (per instructions).  

**Preserved Alternatives:**  
- The exact missing output(s) in the acceptance rule are unresolved.  
- The order of operations (e.g., tuning before assembly) may affect success but was not tested here.  

**Actionable Insight:**  
[reuse skill: prerequisite-validation-for-processing-steps | when: before executing finish_work_order | provides: prerequisite validation for processing steps]
Always verify that **all required outputs** (including `assemble_unit` and `package_unit`) are completed and available **before** invoking `finish_work_order`.
