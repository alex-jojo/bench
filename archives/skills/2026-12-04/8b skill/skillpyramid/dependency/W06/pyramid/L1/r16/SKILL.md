---
name: dependency-w06-r16
description: |
  Provisional Skill: Tuning-Station Output Dependency with Reused Joint Shaping
---

### Provisional Skill: Tuning-Station Output Dependency with Reused Joint Shaping  
**Supported Rule**: To produce `output:tune_unit`, the **assemble_unit** output must be completed prior to invoking the `tune_unit` tool. This requires the **shape_joint** output as a prerequisite for **assemble_unit**.  
**Applicability**: This rule applies to work orders targeting `output:tune_unit` where the starting stock includes `output:treat_core` and `output:activate_joint` but lacks `output:assemble_unit` or `output:shape_joint`.  
**Observed Evidence**:  
- The trajectory failed at step 4 (`tune_unit`) due to a **missing_processing_prerequisite** for `assemble_unit`.  
- Prior steps completed `shape_joint`, `calibrate_bench`, and `form_core`, but **`assemble_unit` was omitted**.  
- The terminal diagnostic explicitly cited a prerequisite failure, implicating an unmet dependency for `tune_unit`.  

**Workflow Adjustments**:  
- Explicitly reuses the `reuse-shape-joint` skill to ensure `output:shape_joint` is available before proceeding.  

## Purpose
Produce the `output:tune_unit` by first reusing the `reuse-shape-joint` skill to generate `output:shape_joint`, then executing the `assemble_unit` and `tune_unit` tools.

## When to Use
When the target output is `output:tune_unit` and the starting stock includes `output:treat_core` and `output:activate_joint`, but lacks `output:shape_joint` or `output:assemble_unit`.

## Inputs / Expected Context
- `output:treat_core` must be present in starting_stock.
- `output:activate_joint` must be present in starting_stock.

## Workflow
1. [reuse skill: reuse-shape-joint | when: output:activate_joint is available | provides: output:shape_joint]
2. Execute the `assemble_unit` tool to generate `output:assemble_unit`.
3. Execute the `tune_unit` tool to generate `output:tune_unit`.

## Verification
Check that `output:tune_unit` is available in `available_outputs` after completing all steps.

## Constraints / Guardrails
- This operation is single-use; repeating it after success will scrap the workpiece.
- Requires `output:treat_core` and `output:activate_joint` to be present in starting_stock.
- The `reuse-shape-joint` reuse ensures `output:shape_joint` is available before `assemble_unit`.

## Output
- `output:tune_unit` produced by the tuning-station.
