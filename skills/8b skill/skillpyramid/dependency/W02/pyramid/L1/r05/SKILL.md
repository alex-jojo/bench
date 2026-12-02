---
name: dependency-w02-r05
description: |
  Product-Luma Assembly Workflow with Sequential Prerequisite Validation
---

### Provisional Skill: Product-Luma Assembly Workflow with Sequential Prerequisite Validation  
**Supported Rules:**  
- **Dependency Order:** `form_core` → `activate_joint` → `shape_joint` → `calibrate_bench` → `assemble_unit` → `finish_work_order`.  
- **Starting Stock Condition:** If `treat_core` is already present in the supplied stock, it is not required to perform `treat_core`.  

**Observations:**  
- The trajectory successfully completed the product-luma task by executing the above sequence, with each step adding a required output and increasing the process score.  
- `treat_core` was not called, as it was already in the starting stock, confirming that its absence from the steps does not invalidate the workflow.  

**Untested Possibility:**  
If `treat_core` were absent from the starting stock, the workflow might require an additional step (`treat_core`) before `form_core`. However, this case rules out such a need here.  

**Alternative Explanations:**  
- The sequence could still succeed without `treat_core` if it is implicitly included in the starting stock or another unobserved prerequisite.  
- The order of `calibrate_bench` and `assemble_unit` might be flexible, but the observed trajectory adheres to the fixed rules.  

**Applicability:**  
This skill applies only when `treat_core` is pre-present in the starting stock and the target is product-luma.

## Purpose
Enforces sequential processing with explicit input-output dependencies for product-luma assembly, delegating prerequisite validation to a shared atomic skill.

## When to Use
For product-luma assembly workflows where `treat_core` is pre-present in starting stock and sequential execution with dependency enforcement is required.

## Inputs / Expected Context
- Defined sequence: `form_core` → `activate_joint` → `shape_joint` → `calibrate_bench` → `assemble_unit` → `finish_work_order`
- Availability of starting stock containing `treat_core` (optional)
- Access to inspection tools for verifying intermediate results
- [reuse skill: sequential-prerequisite-validation | when: `treat_core` is available | provides: dependency validation and sequencing]

## Workflow
1. [reuse skill: sequential-prerequisite-validation | when: `treat_core` is available | provides: dependency validation and sequencing]
2. Execute operations in dependency order: `form_core` → `activate_joint` → `shape_joint` → `calibrate_bench` → `assemble_unit`
3. Use inspection to confirm prerequisite completion and available_outputs after each operation
4. Use `finish_work_order` for product acceptance

## Verification
- Confirm prerequisite outputs are present in available_outputs
- Ensure operations are executed in correct dependency order
- Validate submission tool aligns with acceptance rules
- Confirm no missing_processing_prerequisite errors occur

## Constraints / Guardrails
- **Strict Order Enforcement**: Rearranging steps causes prerequisite failures
- **No Parallel Execution**: Dependent operations must execute sequentially
- **Premature Submission**: Submitting without complete outputs results in rejection
- **Dynamic Dependencies**: Acceptance rules may require additional outputs beyond the sequence
- **Resource Management**: Work units are consumed per operation and cannot be reused
