---
name: dependency-w02-r10
description: |
  Sequential Processing for Product-Nova Assembly using prerequisite validation
---

### Sequential Processing for Product-Nova Assembly  
**Supported Rules**:  
1. **Core Preparation**: `treat_core` → `form_core` → `shape_joint` → `activate_joint` (core and joint must be treated, formed, shaped, and activated in sequence).  
2. **Calibration and Assembly**: `calibrate_bench` must precede `assemble_unit` to ensure alignment.  
3. **Tuning**: `tune_unit` is required after assembly to finalize adjustments.  
4. **Submission**: `finish_work_order` requires all seven outputs (`treat_core`, `form_core`, `shape_joint`, `activate_joint`, `calibrate_bench`, `assemble_unit`, `tune_unit`) to meet the product-nova acceptance rule.  

**Observations**:  
- The trajectory confirms that all seven outputs are necessary and must be produced in the specified order.  
- Skipping any step (e.g., omitting `calibrate_bench`) would leave the product incomplete, as evidenced by the terminal success relying on all outputs.  
- The order of operations is irreversible; rearranging steps (e.g., assembling before calibrating) would fail due to missing prerequisites.  

**Unresolved Cases**:  
- **Alternative Orderings**: Could `tune_unit` be performed earlier? The evidence rules this out, as `assemble_unit` must complete before tuning.  
- **Redundancy**: Is `activate_joint` strictly required? The trajectory includes it, but no step explicitly depends on it, leaving ambiguity.  

**Caveats**:  
- This sequence is optimal for the observed case but does not generalize to "always" or "never" rules.  
- Missing steps (e.g., omitting `shape_joint`) would scrap the workpiece, as seen in the single-call cost penalty.

## Purpose
Enforces sequential processing for Product-Nova assembly by reusing the shared prerequisite validation framework.

## When to Use
For assembling Product-Nova when strict sequential execution with dependency enforcement is required.

## Inputs / Expected Context
- Access to `sequential-prerequisite-validation` for dependency management
- Availability of starting stock or pre-processed outputs
- Acceptance rules specifying required outputs for submission
- Inspection tools for verifying intermediate results

## Workflow
[reuse skill: sequential-prerequisite-validation | when: "product-nova assembly" | provides: "validated sequential execution"]  
1. **Dependency Chain**: Execute `treat_core` → `form_core` → `shape_joint` → `activate_joint` for core preparation  
2. **Calibration**: Run `calibrate_bench` before `assemble_unit`  
3. **Final Tuning**: Perform `tune_unit` after assembly completion  
4. **Submission**: Use `finish_work_order` with all seven required outputs

## Verification
- Confirm all seven outputs are present in available_outputs  
- Ensure operations follow the validated sequence  
- Validate submission tool aligns with product-nova acceptance rules  
- Confirm no missing_processing_prerequisite errors occur

## Constraints / Guardrails
- **Strict Order Enforcement**: Rearranging steps causes prerequisite failures  
- **No Parallel Execution**: Dependent operations must execute sequentially  
- **Premature Submission**: Submitting without complete outputs results in rejection  
- **Dynamic Dependencies**: Acceptance rules may require additional outputs beyond the sequence  
- **Resource Management**: Work units are consumed per operation and cannot be reused

## Output
A validated sequence of processed outputs meeting the product-nova acceptance criteria, ready for submission
