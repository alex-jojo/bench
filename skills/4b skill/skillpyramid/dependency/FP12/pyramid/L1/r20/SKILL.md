---
name: dependency-fp12-r20
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The trajectory establishes that the required operations for the work order were completed in sequence, leading to the successful publication of the complete model. Key steps—building wall footprints, extruding walls, resolving door positions, and cutting openings—were executed in order, with each step producing necessary outputs (e.g., `wall_footprints`, `wall_solids`, `door_positions`, `walls_with_openings`). The final publication (`publish`) was accepted, confirming the deliverable met requirements.  

**Observed Rules:**  
1. **Order Dependency:** `resolve_door_positions` must precede `cut_openings` to ensure door openings are correctly located in wall solids.  
2. **Inventory Completeness:** The `publish` tool was used only after all required artifacts (`assembled_plan`, `walls_with_openings`, etc.) were confirmed in the inventory.  
3. **Single-Use Processing:** No redundant operations were performed (e.g., `extrude_walls` was not repeated).  

**Untested Possibility:**  
Could `split_intersections` or `extract_wall_axes` be omitted if `wall_network` and `split_axes` are already sufficient for the model? The trajectory did not test this, as `wall_network` was explicitly used in the starting stock.  

**Alternative Explanation:**  
The success of the task could alternatively arise from a different order of operations (e.g., `stitch_sheets` before `extrude_walls`), but the trajectory’s steps were sufficient and aligned with the required output. The evidence does not rule out other valid sequences, but the given path was effective.  

**Trajectory ID:** R20  
**Key Observations:**  
- `process_score` reached 1.0, indicating all required operations were completed without failure.  
- `candidate_voided` remained false, confirming no irreversible errors occurred.

# Provisional Skill: dependency-fp12-r20

## Purpose
Execute a sequence of operations to complete the work order by resolving door positions and generating the final model.

## When to Use
When wall footprints, wall solids, and room boundaries are available, and the assembled plan requires precise door placement.

## Inputs / Expected Context
- `wall_footprints` from `build_wall_footprints`
- `wall_solids` from `extrude_walls`
- `room_boundaries` from `trace_rooms`
- `assembled_plan` from `stitch_sheets`

## Workflow
1. [reuse skill: resolve-door-positions | when: wall axes, room boundaries, and wall network are available | provides: door positions in model coordinates]
2. Use `door_positions` to generate `walls_with_openings` via `cut_openings`
3. Confirm all outputs (`assembled_plan`, `walls_with_openings`) are in the inventory
4. Publish the final model

## Verification
- `door_positions` must be present in the inventory before `cut_openings`
- `publish` is valid only after all required artifacts are confirmed

## Constraints / Guardrails
- Cannot skip `resolve_door_positions` before `cut_openings`
- No redundant operations allowed (e.g., `extrude_walls` cannot be repeated)
- `wall_network` must be explicitly used in starting stock

## Output
Completed model with accurate door placements and validated outputs
