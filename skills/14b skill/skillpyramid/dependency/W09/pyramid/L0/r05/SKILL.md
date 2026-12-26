---
name: dependency-w09-r05
description: |
  Provisional Skill: Core Formation and Assembly for Product-Luma
---

### Provisional Skill: Core Formation and Assembly for Product-Luma

**Observed Conditions**:  
- The treated core (`output:treat_core`) was pre-present in the starting stock.  
- The `form_core` operation was executed, producing `output:form_core`.  
- The `assemble_unit` operation was executed, producing `output:assemble_unit`.  
- Submission via `finish_work_order` succeeded, indicating these outputs satisfied the product-luma acceptance rule.  

**Supported Rules**:  
1. **Required Outputs**: When `output:treat_core` is pre-present, `form_core` and `assemble_unit` are necessary to complete product-luma.  
2. **Submission Tool**: `finish_work_order` is valid for product-luma if all required outputs (including pre-present `treat_core`) are available.  

**Untested Possibilities**:  
- Whether other operations (e.g., `shape_joint`, `tune_unit`) could also contribute to product-luma in alternative configurations.  
- Whether `treat_core` is strictly required or if `form_core` alone could suffice if `treat_core` were absent.  

**Evidence-Ruled-Out Cases**:  
- Repeating operations (e.g., re-running `form_core`) would scrap the workpiece, as no such attempt occurred here.  
- The trajectory confirms `treat_core` is not a processing step here, as it was pre-present.  

**Alternative Explanations Preserved**:  
- The acceptance rule for product-luma may vary across instances (e.g., requiring additional steps like `package_unit` in other contexts).  
- The pre-presence of `treat_core` might be specific to this work order and not a universal prerequisite.  

This skill applies to scenarios where `treat_core` is pre-present and product-luma is the target. Independent operations (e.g., calibration, tuning) remain untested here.
