---
name: dependency-w10-r20
description: |
  Provisional Skill: Product Assembly and Calibration Workflow
---

### Provisional Skill: Product Assembly and Calibration Workflow

**Observed Rules & Dependencies**  
- **Required Steps for Delivery**: The trajectory confirms that `treat_core`, `assemble_unit`, `calibrate_bench`, and `tune_unit` are **necessary** steps for progressing toward delivery. These operations were completed in sequence without irreversible failure.  
- **Insufficient for Delivery**: The final `deliver` action was rejected, indicating that the set of completed operations (including `tune_unit`) does **not satisfy delivery acceptance rules**. The acceptance rule likely requires additional outputs or a different ordering.  

**Untested Possibilities**  
- **Missing Output**: The `package_unit` operation was never executed. Since delivery requires "all outputs in its acceptance rule," and `package_unit` is a standalone tool, it may be a required prerequisite for delivery (not ruled out by evidence).  
- **Order Dependency**: The sequence of operations (e.g., calibrating the bench before tuning) might conflict with hidden dependencies. The evidence does not confirm whether reordering steps (e.g., `calibrate_bench` after `tune_unit`) would resolve the rejection.  

**Unresolved Cases**  
- The exact acceptance rule for delivery is unspecified. While the trajectory includes `tune_unit`, the rejection implies that **at least one required output is missing** (e.g., `package_unit`, a treated core, or a calibrated fixture).  
- The starting stock included `shape_joint` and `activate_joint`, but their role in the final product is unclear. They may be irrelevant or required for a different acceptance path.  

**Actionable Insight**  
To meet delivery requirements, test whether `package_unit` is a missing prerequisite or if reordering calibration/tuning steps resolves the rejection. Avoid repeating failed steps; instead, inspect available outputs post-`tune_unit` to identify gaps.

## Workflow
1. [reuse skill: core-formation-and-assembly-prerequisites | when: core and assembly prerequisites needed | provides: form_core and assemble_unit]
2. Run `treat_core` tool to produce `output:treat_core`
3. Run `calibrate_bench` tool to produce `output:calibrate_bench`
4. Run `tune_unit` tool to produce `output:tune_unit`

## Inputs / Expected Context
- Starting stock must not already include `output:form_core` or `output:assemble_unit`
- No prior processing of these outputs in the current work order
- `output:treat_core`, `output:calibrate_bench`, and `output:tune_unit` must be explicitly required by downstream workflows

## Verification
- Confirm `output:form_core` and `output:assemble_unit` are present via reuse reference
- Confirm `output:treat_core`, `output:calibrate_bench`, and `output:tune_unit` are present in `available_outputs` after execution
- Ensure no work-unit exhaustion or irreversible failures occurred during processing

## Constraints / Guardrails
- The reuse reference must be completed before subsequent steps
- Cannot skip or reorder steps within this workflow
- Only applicable when all listed outputs are explicitly required by downstream workflows
