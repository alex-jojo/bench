---
name: dependency-fp01-r05
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The sequence of operations `build_wall_footprints`, `extrude_walls`, `resolve_door_positions`, and `cut_openings` is required to generate `walls_with_openings` for the deliverable "Deliver the walls with all scheduled openings cut."  

**Observations Establish:**  
- The trajectory confirms that `cut_openings` (Step 4) produces the required output `walls_with_openings`, which is then published (Step 5) with `task_success: true`.  
- All prior steps (building footprints, extruding walls, resolving door positions) are necessary to enable `cut_openings`, as their outputs (`wall_footprints`, `wall_solids`, `door_positions`) are explicitly used in subsequent steps.  
- The inventory after Step 4 includes `walls_with_openings`, satisfying the deliverable’s requirement.  

**Untested Possibility vs. Ruled-Out Explanation:**  
- **Untested:** Could `walls_with_openings` be generated without `cut_openings` (e.g., via a different tool like `split_intersections` or `weld_endpoints`)? The trajectory does not explore this, and no evidence rules it out.  
- **Ruled-Out:** `calibrate_east_sheet` or `calibrate_west_sheet` are irrelevant here, as their outputs (`east_metric`, `west_metric`) are not used in the sequence leading to `walls_with_openings`.  

**Alternative Explanations:**  
- The success of `cut_openings` depends on prior steps, but alternative methods (e.g., modifying `wall_solids` directly) are not tested.  
- The final publication could theoretically fail if `walls_with_openings` were missing, but the trajectory confirms its presence.  

**Key Rule:**  
The required output `walls_with_openings` is only achievable via `cut_openings` after `wall_solids` and `door_positions` are resolved, as per the trajectory’s confirmed steps.

# Wall Modification

## Purpose
Provide a reusable capability to modify walls, resolve openings, and create floor slabs in a coordinated workflow.

## When to Use
When adjusting wall structures, positioning openings, or generating floor slabs as part of a larger architectural model.

## Inputs / Expected Context
- Wall axes and network definitions
- Room boundaries and floor plans
- Scheduled openings and door positions

## Workflow
1. [reuse skill: wall_modification | when: resolve door positions | provides: resolve door positions]
2. [reuse skill: wall_modification | when: cut openings | provides: cut openings]
3. [reuse skill: wall_modification | when: build floor slabs | provides: build floor slabs]

## Verification
Confirm that wall modifications, openings, and floor slabs are present in the inventory and align with the model's requirements.

## Constraints / Guardrails
- Cannot repeat completed wall processing steps.
- Requires valid wall axes, network, and room boundaries for accurate modifications.
- Must follow the sequence of resolving openings before cutting them.

## Output
Modified walls with scheduled openings and floor slabs, ready for final model integration.
