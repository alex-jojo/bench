---
name: dependency-fp01-r07
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The trajectory confirms that `resolve_door_positions`, `cut_openings`, and `build_floor_slabs` are critical for generating required outputs. This skill delegates to `wall_modification` to coordinate wall adjustments, opening resolution, and floor slab creation in a unified workflow.

**Observed Conditions:**  
- `resolve_door_positions`, `cut_openings`, and `build_floor_slabs` were not executed in the trajectory (steps 1–5).  
- The final `publish` action failed due to missing `door_positions`, highlighting a dependency gap.  
- The available outputs after step 5 included `assembled_plan`, `split_axes`, `wall_axes`, but not `door_positions`.  

**Untested Possibility vs. Evidence:**  
- **Untested:** Could `door_positions` be inferred from `wall_solids` or `walls_with_openings` without explicit resolution?  
- **Rules Out:** The tools explicitly link `resolve_door_positions` to `door_positions` (see tool definition), and no other tool produces this output.  

**Unresolved Case:**  
The trajectory’s failure to call `resolve_door_positions` confirms that `door_positions` must be explicitly resolved after wall axis/split axis processing to meet the target output.  

**Trajectory ID:** R07  
**Key Observation:** Publication rejection confirmed `door_positions` was unmet, aligning with the tool’s explicit requirement.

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
1. [reuse skill: wall_modification | when: wall axes and network defined | provides: modified walls with openings and floor slabs]

## Verification
Confirm that wall modifications, openings, and floor slabs are present in the inventory and align with the model's requirements.

## Constraints / Guardrails
- Cannot repeat completed wall processing steps.
- Requires valid wall axes, network, and room boundaries for accurate modifications.
- Must follow the sequence of resolving openings before cutting them.

## Output
Modified walls with scheduled openings and floor slabs, ready for final model integration.
