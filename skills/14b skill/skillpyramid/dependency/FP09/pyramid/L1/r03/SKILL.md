---
name: dependency-fp09-r03
description: |
  Provisional Skill: **Build Floor Slabs Before Final Publication**
---

### Provisional Skill: **Build Floor Slabs Before Final Publication**

**Observations from Trajectory R03:**  
- The trajectory completed wall-related steps (`resolve_door_positions`, `trace_rooms`, `build_wall_footprints`, `extrude_walls`, `cut_openings`) but **did not execute `build_floor_slabs`**, which was required for the target "Deliver the room floors and walls with all scheduled door openings."  
- The `publish` attempt failed, indicating that the `complete_model` deliverable required **both floor slabs and walls_with_openings** (which were present).  

**Supported Rule:**  
- To satisfy the target, **`build_floor_slabs` must be executed** after `cut_openings` (or earlier, if dependencies allow) to ensure all components of the `complete_model` are present before submission.  

**Untested Possibility vs. Ruled-Out Cases:**  
- **Untested:** Whether `build_floor_slabs` could be reordered earlier in the workflow (e.g., before wall extrusion) without conflicts.  
- **Ruled Out:** The assumption that `floor_slabs` were already in `starting_stock` (they were not listed in the initial inventory).  

**Alternative Explanations:**  
- The failure might also stem from missing `metric_mosaic` or other calibration steps, but the trajectory’s `starting_stock` already included `assembled_plan`, which likely satisfies calibration requirements.  

**Applicability:**  
- This rule applies to instances where the deliverable explicitly requires room floors (e.g., `complete_model` in this case). Future tasks should prioritize `build_floor_slabs` if floors are part of the target.

# Build Floor Slabs for Structural Completion

## Purpose
Generate room floor slabs as the final structural component after ensuring the base plan and wall axes are fully processed.

## When to Use
When the structural base (axes, plan, and wall network) is complete, and the deliverable requires room floors as part of the final model (e.g., `complete_model`).

## Inputs / Expected Context
- `split_axes` and `assembled_plan` (from prior execution of `process-structural-axes`)
- `walls_with_openings` (from wall extrusion and cutting steps)

## Workflow
1. [reuse skill: process-structural-axes | when: structural base required | provides: processed axes and assembled plan]
2. Execute `build_floor_slabs` to generate `floor_slabs` using the validated structural base and wall openings.

## Verification
Confirm `floor_slabs` is present in the inventory and `complete_model` includes both `floor_slabs` and `walls_with_openings`.

## Constraints / Guardrails
- This operation must follow the completion of `process-structural-axes` and wall processing steps.
- Repeating structural base preparation after this operation voids the candidate.

## Output
`floor_slabs` (room floor components) for inclusion in the final deliverable
