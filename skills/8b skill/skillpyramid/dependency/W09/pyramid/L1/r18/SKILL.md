---
name: dependency-w09-r18
description: |
  Provisional Skill: **Core and Joint Preparation for Product-Luma**
---

### Provisional Skill: **Core and Joint Preparation for Product-Luma**

**Supported Rules:**  
1. **Core Treatment and Formation**: [reuse skill: treat-core-operation | when: core-treatment required | provides: output:treat_core] and `form_core` are critical prerequisites for product-luma, as their completion (with process scores 0.25 and 0.5, respectively) aligns with the required output thresholds.  
2. **Joint Shaping and Calibration**: `shape_joint` and `calibrate_bench` must be executed sequentially, as their outputs (`output:shape_joint`, `output:calibrate_bench`) are included in the available_outputs post-steps 2 and 3.  
3. **Submission Dependency**: The `finish_work_order` tool requires all outputs in the product-luma acceptance rule. The terminal rejection (`publication_rejected`) confirms that at least one required output was missing at submission (e.g., `assemble_unit`, `package_unit`, or `tune_unit`).  

**Applicability:**  
This skill applies to product-luma workflows where the starting stock includes `output:activate_joint`. It establishes that core and joint preparation steps ([reuse skill: treat-core-operation | when: core-treatment required | provides: output:treat_core], `form_core`, `shape_joint`, `calibrate_bench`) are mandatory, but **does not confirm** whether additional steps like `assemble_unit` or `tune_unit` are always required.  

**Unresolved Cases:**  
- The evidence rules out completing only the first four steps ([reuse skill: treat-core-operation | when: core-treatment required | provides: output:treat_core], `shape_joint`, `calibrate_bench`, `form_core`) as sufficient for product-luma.  
- An untested possibility remains: whether `assemble_unit` or `package_unit` are optional in certain configurations, though the terminal rejection suggests they are likely required.  

**Preserved Alternatives:**  
- The workflow might require `assemble_unit` and `tune_unit` in addition to the core/joint steps.  
- The `finish_work_order` submission could depend on a subset of outputs, but the observed rejection invalidates this hypothesis.  

**Observation Summary:**  
The trajectory confirms that [reuse skill: treat-core-operation | when: core-treatment required | provides: output:treat_core], `form_core`, `shape_joint`, and `calibrate_bench` are executed and their outputs are available. However, the submission fails, indicating missing outputs in the product-luma acceptance rule. This establishes that core/joint preparation is necessary but insufficient on its own.
