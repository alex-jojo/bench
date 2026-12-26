---
name: dependency-fp09-r07
description: |
  Skill: Door Position Resolution Dependency with Wall Network Prerequisites
---

### Skill: Door Position Resolution Dependency  
**Rule**: To achieve the target deliverable (`door_positions`), the `resolve_door_positions` tool must be executed **after** the wall network is fully constructed.  
**Applicability**: This rule applies when the required output `door_positions` is missing from the inventory at submission.  
**Observations**:  
- Trajectory `R07` failed because `door_positions` was absent when `publish` was called (step 5).  
- No step in the trajectory used `resolve_door_positions`, which is the sole tool producing this output.  
- Earlier steps (e.g., `calibrate_east_sheet`, `stitch_sheets`) do not generate `door_positions`.  

**Unresolved Case**:  
- The tool `resolve_door_positions` may depend on unobserved prerequisites (e.g., `wall_solids` or `assembled_plan`). However, the evidence does not confirm or deny this, as the trajectory did not execute this step.  

**Alternative Explanation**:  
- If `door_positions` were generated via an unlisted tool or workflow, the rule would not hold. However, the toolset explicitly defines `resolve_door_positions` as the sole producer of this output.  

**Outcome**:  
- The trajectory’s failure rules out the possibility of deriving `door_positions` without explicitly invoking `resolve_door_positions`.  
- This does not establish an "always" rule, as other workflows (not tested here) might differ.

## Inputs / Expected Context
- `wall_network` from fragment calibration and geometric processing  
- `assembled_plan` for coordinate alignment  
- `wall_solids` for structural reference  

## Workflow
1. [reuse skill: wall-network-calibration-and-construction | when: wall_network is missing | provides: coherent wall network]  
2. Execute `resolve_door_positions` to determine opening locations in model coordinates.  

## Verification
Confirm presence of `door_positions` in inventory after execution.  

## Constraints / Guardrails
- Requires complete wall network construction as prerequisite  
- Cannot be applied to non-fragmented or uncalibrated plans  
- Must precede `publish` for deliverable completeness
