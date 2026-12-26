---
name: dependency-fp01-r19
description: |
  Provisional Skill: Floor and Wall Construction Dependency
---

### Provisional Skill: Floor and Wall Construction Dependency

**Supported Rule**:  
To deliver a complete floor-plan model with rooms and door openings, **floor slabs must be built** (`build_floor_slabs`) and **walls with openings must be processed** (`cut_openings` after `extrude_walls`). These operations are required for the `complete_model` deliverable.

**Applicability**:  
- Observed in trajectory **R19**: The attempt to `publish` failed because the required outputs (`floor_slabs`, `walls_with_openings`) were never generated. The steps executed (e.g., `stitch_sheets`, `weld_endpoints`) prepared the plan but did not address floor or wall construction.  
- The `starting_stock` included `west_metric` but not `floor_slabs` or `walls_with_openings`, confirming these were missing.

**Unresolved Cases**:  
- **Untested possibility**: Could `extrude_walls` → `cut_openings` be sufficient for walls_with_openings without `build_floor_slabs`?  
- **Evidence rules out**: The failure to `publish` confirms that neither `floor_slabs` nor `walls_with_openings` were present in the inventory at submission.  

**Alternative Explanations**:  
- The `trace_rooms` tool might indirectly contribute to room boundaries, but it does not produce floor slabs.  
- `resolve_door_positions` (producing `door_positions`) was not used in R19, but it is a prerequisite for `cut_openings`.  

**Trajectory Reference**:  
- R19: `publish` rejected due to missing `floor_slabs` and `walls_with_openings` despite completing plan preparation steps.

# Floor and Wall Construction Dependency

## Purpose
Ensure floor slabs and wall openings are generated as required for the complete_model deliverable, after foundational plan preparation

## When to Use
When constructing floor-plan models that require both structural elements (floor slabs) and wall systems (walls with openings) following plan preparation steps

## Inputs / Expected Context
- Plan preparation artifacts (`assembled_plan`, `room_boundaries`, `wall_network`) from [reuse skill: plan-preparation-workflow]
- No prior `floor_slabs` or `walls_with_openings` in inventory

## Workflow
1. [reuse skill: plan-preparation-workflow | when: plan calibration needed | provides: assembled_plan, split_axes, wall_network, room_boundaries]
2. Execute `build_floor_slabs` to generate `floor_slabs`
3. Execute `extrude_walls` → `cut_openings` sequence to generate `walls_with_openings`

## Verification
Confirm presence of:
- `floor_slabs` (from `build_floor_slabs`)
- `walls_with_openings` (from `extrude_walls` → `cut_openings`)

## Constraints / Guardrails
- Requires successful completion of plan-preparation-workflow
- Fails if `floor_slabs` or `walls_with_openings` are missing at submission
- Cannot be reused if all required outputs already exist in inventory

## Output
Construction artifacts required for complete_model:
- Floor slabs (`floor_slabs`)
- Walls with openings (`walls_with_openings`)
