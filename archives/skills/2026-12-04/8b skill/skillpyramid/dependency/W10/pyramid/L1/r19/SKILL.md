---
name: dependency-w10-r19
description: |
  Provisional Skill: Core Formation and Joint Activation as Foundational Steps with Direct Tool Reuse
---

### Provisional Skill: Core Formation and Joint Activation as Foundational Steps with Direct Tool Reuse  
**Supported Rules:**  
- [reuse skill: direct-tool-application | when: `treat_core` is in starting_stock | provides: `form_core`]  
- [reuse skill: direct-tool-application | when: `activate_joint` input is available | provides: `activate_joint`]  
- [reuse skill: direct-tool-application | when: `shape_joint` input is available | provides: `shape_joint`]  
- The `assemble_unit` and `shape_joint` steps depend on prior activation and core formation.  

**Observations Establish:**  
- The trajectory successfully completed `form_core`, `activate_joint`, `assemble_unit`, and `shape_joint`, producing 4 outputs.  
- The `finish_work_order` submission failed, indicating the product-vela acceptance rule requires **additional outputs** not yet fulfilled (e.g., calibration, tuning, or packaging).  

**Untested Possibilities:**  
- `calibrate_bench` or `tune_unit` might be required for product-vela qualification.  
- `package_unit` could be a missing step if delivery requires packaging.  

**Evidence Rules Out:**  
- The product-vela acceptance rule does **not** include only the 4 completed outputs.  
- Repeating `form_core` or `activate_joint` after completion would scrap the workpiece.  

**Unresolved Cases:**  
- The exact acceptance rule for product-vela remains unspecified.  
- Whether `treat_core` (starting stock) or `form_core` (processed step) is sufficient for core requirements.  

**Recommendation:** Prioritize missing steps like `calibrate_bench` or `tune_unit` before final submission.
