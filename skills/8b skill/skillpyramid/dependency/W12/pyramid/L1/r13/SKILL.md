---
name: dependency-w12-r13
description: |
  Skill: Form Core as Prerequisite for Assembly
---

### Skill: Form Core as Prerequisite for Assembly  
**Supported Rules**:  
- **Rule**: `assemble_unit` requires `form_core` as an input.  
- **Applicability**: This rule applies when the target is to produce `output:assemble_unit`, and `form_core` has not been completed.  
- **Observations**:  
  - The trajectory failed at `assemble_unit` due to a `missing_processing_prerequisite` error, despite completing `treat_core`, `shape_joint`, `calibrate_bench`, and `tune_unit`.  
  - The starting stock included `activate_joint` but not `form_core`, which was not executed in the sequence.  
  - The failure rules out the possibility that `form_core` is unnecessary for `assemble_unit`.  

**Unresolved Cases**:  
- **Alternative**: `assemble_unit` might require additional prerequisites (e.g., `treat_core` or `calibrate_bench`), but the evidence does not confirm this.  
- **Untested Possibility**: The order of `form_core` relative to other steps (e.g., `treat_core`) may affect success, but this requires further validation.  

**Preserved Constraints**:  
- Independent operations like `shape_joint` or `calibrate_bench` can be performed in parallel or reordered, but `form_core` must precede `assemble_unit`.  
- The `assemble_unit` step cannot succeed without `form_core`, regardless of other completed outputs.  

**Citation**:  
- The terminal cause of the trajectory (`missing_processing_prerequisite`) directly links to the absence of `form_core` when attempting `assemble_unit`.

## Purpose
Ensure `form_core` is executed before `assemble_unit` through direct tool application when inputs are available.

## When to Use
- Target deliverable requires `output:assemble_unit`
- `form_core` is not completed in starting_stock
- Required inputs for `form_core` are available

## Inputs / Expected Context
- Starting stock with `activate_joint` (from `shape_joint` output)
- No `form_core` in starting_stock
- No prior `form_core` processing in episode_completed_operations

## Workflow
1. [reuse skill: direct-tool-application | when: form_core is required | provides: formed core output]
2. Confirm `output:form_core` is available in available_outputs
3. Proceed to `assemble_unit` with `form_core` as prerequisite
4. Validate `assemble_unit` success via inspection or delivery acceptance

## Verification
- Confirm `output:form_core` is present in available_outputs
- Validate `assemble_unit` execution with `form_core` as input
- Ensure no unnecessary processing steps were executed

## Constraints / Guardrails
- Only applicable when `form_core` is missing from starting_stock
- Cannot handle workflows requiring intermediate steps (e.g., calibration, core-forming)
- Does not account for hidden dependencies not detected in starting_stock

## Output
- `output:form_core` from direct tool application
- Submission confirmation via `finish_work_order` or `deliver`
