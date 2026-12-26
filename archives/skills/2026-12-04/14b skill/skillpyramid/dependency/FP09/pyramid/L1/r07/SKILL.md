---
name: dependency-fp09-r07
description: |
  Provisional Skill: Door Position Calibration Workflow
---

### Provisional Skill: Door Position Calibration Workflow

**Supported Rule**:  
To generate `door_positions`, the following sequence is required:  
1. [reuse skill: process-structural-axes | when: structural base preparation | provides: processed axes and assembled plan]  
2. Resolve door positions in model coordinates (`resolve_door_positions`).  

**Applicability**:  
- Observed in trajectory **R07**: Steps 1–4 were completed, but `resolve_door_positions` was omitted, leading to a failed `publish` attempt.  
- The required output `door_positions` is only produced by `resolve_door_positions`, which was not executed.  

**Untested Possibility**:  
- Could `split_intersections` be skipped if no wall crossings exist? (Not ruled out by evidence.)  

**Evidence-Ruled-Out Cases**:  
- Publishing before `resolve_door_positions` is invalid (trajectory R07’s failed `publish` confirms this).  
- Reusing incomplete outputs (e.g., `split_axes` without `resolve_door_positions`) does not satisfy deliverables.  

**Alternative Explanations**:  
- Missing `calibrate_west_sheet` in starting_stock might require explicit calibration (trajectory R07’s starting_stock included `west_metric`, implying prior calibration).  

**Trajectory Reference**:  
- R07: `door_positions` absent despite `split_intersections` completion; `resolve_door_positions` untested.

## Inputs / Expected Context
- `split_axes` (produced by process-structural-axes)  
- `assembled_plan` (produced by process-structural-axes)  

## Workflow
1. [reuse skill: process-structural-axes | when: structural base preparation | provides: processed axes and assembled plan]  
2. Resolve door positions in model coordinates using `resolve_door_positions` to produce `door_positions`.  

## Verification
Confirm `door_positions` is present in the inventory and validated against model coordinates.  

## Constraints / Guardrails
- This operation must follow `process-structural-axes` and precede any task requiring door placement or structural validation.  
- Repeating calibration or stitching steps after `process-structural-axes` voids the candidate.  

## Output
`door_positions` (model-coordinate door placements)
