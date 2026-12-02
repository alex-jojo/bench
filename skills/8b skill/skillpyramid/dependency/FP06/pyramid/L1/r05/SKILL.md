---
name: dependency-fp06-r05
description: |
  Enforce sequential dependency between door position resolution and opening cuts with prerequisite validation
---

### Skill: Sequential Dependency of Door Position Resolution and Opening Cuts with Prerequisite Enforcement  
**Supported Rule**: Resolving door positions (`resolve_door_positions`) must precede cutting openings (`cut_openings`) to achieve `walls_with_openings`. This rule enforces prerequisite validation via a dedicated dependency skill.  
**Applicability**: Valid in this instance where `door_positions` was generated before `cut_openings`, enabling accurate opening placement.  

**Observation Basis**:  
- Trajectory `R05` confirms `resolve_door_positions` (step 6) directly precedes `cut_openings` (step 7), producing `walls_with_openings` (step 7 output).  
- No irreversible failures or voided candidates in the sequence, validating the dependency.  

**Caveat**: This rule is provisional and applies only to the conditions of this instance, where `assembled_plan` and `metric_mosaic` were pre-existing inputs.

## Purpose  
Enforce sequential dependency between door position resolution and opening cuts while validating prerequisites through a dedicated dependency skill.  

## When to Use  
When `resolve_door_positions` is required and the inventory lacks either `wall_solids` or `assembled_plan`, invoke the prerequisite validation skill first.  

## Inputs / Expected Context  
- `wall_solids` (produced by `extrude_walls`)  
- `assembled_plan` (produced by `stitch_sheets`)  

## Workflow  
1. [reuse skill: validate-door-prerequisites | when: resolve_door_positions is required | provides: validated wall_solids and assembled_plan]  
2. Execute `resolve_door_positions` to generate `door_positions`.  
3. Execute `cut_openings` to produce `walls_with_openings`.  

## Verification  
Check that `door_positions` is produced only after prerequisite validation and `cut_openings` completes successfully.  

## Constraints / Guardrails  
- Fails if `wall_solids` or `assembled_plan` is missing after dependency validation.  
- Cannot execute `resolve_door_positions` or `cut_openings` without prerequisite validation.  

## Output  
`walls_with_openings` with guaranteed sequential dependency and prerequisite validation.
