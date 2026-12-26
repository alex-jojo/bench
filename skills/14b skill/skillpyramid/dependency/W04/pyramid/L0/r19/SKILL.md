---
name: dependency-w04-r19
description: |
  Provisional Skill: Product-Luma Assembly Requirements
---

### Provisional Skill: Product-Luma Assembly Requirements

**Established Rules from Observations:**  
- The `finish_work_order` submission failed when the workpiece included:  
  `output:treat_core`, `output:form_core`, `output:activate_joint`, `output:tune_unit`, `output:shape_joint`, and `output:calibrate_bench` (from starting stock).  
- This implies the acceptance rule for `product-luma` requires **additional outputs** beyond these, as the submission was rejected despite completing 5/5 listed steps.  

**Untested Possibility:**  
- The `assemble_unit` or `package_unit` outputs may be required for `product-luma` acceptance (not observed in this trajectory).  

**Evidence-Ruled-Out Cases:**  
- Completing only `treat_core`, `form_core`, `activate_joint`, `tune_unit`, and `shape_joint` is **insufficient** for `product-luma` acceptance.  
- Repeating steps (e.g., re-running `tune_unit`) would scrap the workpiece, as per the "single-use processing" rule.  

**Alternative Explanations Preserved:**  
- The `tune_unit` output might be optional if the acceptance rule depends on `assemble_unit` or `package_unit` instead.  
- The `calibrate_bench` starting stock might be a prerequisite but not a standalone requirement.  

**Applicability:**  
For future `product-luma` tasks, prioritize completing `assemble_unit` and `package_unit` after core/joint processing, as these were untested in this case. Inspect available outputs before submission to ensure all acceptance-rule components are present.
