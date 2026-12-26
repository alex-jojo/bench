---
name: dependency-w09-r05
description: |
  Provisional Skill: Product-Luma Acceptance Rule with Core Treatment
---

### Provisional Skill: Product-Luma Acceptance Rule  
**Supported Rules**:  
- **Required Outputs**: `assemble_unit` and `treat_core` (produced via `treat-core-operation`).  
- **Processing Sequence**:  
  1. [reuse skill: treat-core-operation | when: `treat_core` required | provides: `output:treat_core`]  
  2. `form_core` to generate `output:form_core`  
  3. `assemble_unit` to produce `output:assemble_unit`  
- **Submission Tool**: `finish_work_order` is valid when both `assemble_unit` and `treat_core` are available.  

**Applicability**:  
This sequence applies to product-luma targets where `treat_core` is generated via the core-treatment station. The observed trajectory confirms that `form_core` and `assemble_unit` are sufficient for acceptance, bypassing other tools like `calibrate_bench` or `shape_joint`.  

**Unresolved Cases**:  
- **Dependency of `form_core`**: The evidence still does not clarify whether `treat_core` is a prerequisite for `form_core`. While `treat_core` is now produced by the `treat-core-operation` skill, the tool `form_core` was executed independently, suggesting it may not require `treat_core`.  
- **Alternative Paths**: Untested possibilities include using `calibrate_bench` or `shape_joint` prior to `form_core`, but the terminal success rules out their necessity in this case.  

**Observations**:  
- `form_core` and `assemble_unit` were the only processing steps executed, aligning with the terminal acceptance of `product-luma`.  
- The `inspect` step validated `form_core` completion, confirming its role in the workflow.  
- The submission via `finish_work_order` succeeded without requiring additional outputs, indicating the target acceptance rule is met by `assemble_unit` and `treat_core`.  

**Limitations**:  
This skill is provisional and applies only to instances where `treat_core` is generated via the `treat-core-operation` skill. It does not generalize to scenarios requiring additional outputs or alternative processing orders.
