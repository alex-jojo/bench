---
name: dependency-fp02-r04
description: |
  Provisional Skill: **Verify Complete Model Inventory Before Submission**
---

### Provisional Skill: **Verify Complete Model Inventory Before Submission**

**Supported Rules:**  
- **Publishing requires all artifacts in `required_output` (e.g., `complete_model`)**. The trajectory shows that even with `floor_slabs`, `wall_network`, and `door_positions` present, `publish` failed, indicating missing components (likely `walls_with_openings` or `wall_footprints`).  
- **Processing order matters**: `resolve_door_positions` must precede `cut_openings` to ensure openings align with calibrated positions.  

**Applicability:**  
- Use `inspect` to confirm inventory contains `floor_slabs`, `walls_with_openings`, and `room_boundaries` before `publish`.  
- If `wall_solids` or `wall_footprints` are missing, invoke `extrude_walls` or `build_wall_footprints` first.  
- [reuse skill: extrude-walls-cut-openings-sequence | when: wall_network and door_positions available | provides: walls_with_openings]

**Unresolved Cases:**  
- **Untested possibility**: Whether `metric_mosaic` (already in starting_stock) is required for `complete_model` validation.  
- **Evidence rules out**: The failure to publish after `build_floor_slabs` confirms that floors alone are insufficient; walls with openings are mandatory.  

**Trajectory Evidence:**  
- **R04**: `publish` failed despite `floor_slabs` and `door_positions`, implying `walls_with_openings` (produced by `cut_openings`) was missing.  
- **Starting_stock** included `split_axes` and `wall_axes`, but no `wall_solids` or `wall_footprints`, suggesting prior steps were skipped.  

**Alternative Explanations:**  
- The `complete_model` might require `metric_mosaic` calibration, but this was already in starting_stock.  
- `cut_openings` may depend on `wall_solids` (from `extrude_walls`), which was never executed in this trajectory.

## Workflow
1. [reuse skill: extrude-walls-cut-openings-sequence | when: wall_network and door_positions available | provides: walls_with_openings]

## Inputs / Expected Context
- wall_network (from weld_endpoints or similar operations)
- door_positions (from resolve_door_positions or similar operations)

## Verification
Confirm walls_with_openings is in the inventory after executing the reuse reference.

## Constraints / Guardrails
- Must execute extrude-walls-cut-openings-sequence when wall_network and door_positions are available
- Cannot reuse wall_solids from prior processing (single-use constraint)
- Requires sufficient work units to complete the sequence
- Cannot be applied if wall_network or door_positions are missing

## Output
walls_with_openings (wall solids with scheduled openings cut)
