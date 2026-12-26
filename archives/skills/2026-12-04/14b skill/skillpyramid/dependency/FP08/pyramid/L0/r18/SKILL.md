---
name: dependency-fp08-r18
description: |
  Provisional Skill: Floor-Plan Completion Workflow
---

### Provisional Skill: Floor-Plan Completion Workflow

**Supported Rules:**  
- To deliver a complete floor-plan model (`complete_model`), **both** `floor_slabs` and `walls_with_openings` are required.  
- The sequence `extract_wall_axes → split_intersections → weld_endpoints → build_wall_footprints → extrude_walls` generates `wall_solids` but **does not include door openings** (requires `resolve_door_positions + cut_openings`).  
- `build_floor_slabs` must be executed separately to generate floor outputs.  

**Applicability:**  
- Observed in trajectory **R18**: The failed `publish` step occurred because `walls_with_openings` and `floor_slabs` were absent from the inventory.  
- The starting stock included `assembled_plan` and `metric_mosaic`, but these alone are insufficient for submission.  

**Unresolved Cases:**  
- **Untested possibility**: Could `cut_openings` be applied directly to `wall_solids` without prior `resolve_door_positions`?  
- **Ruled out**: The workflow in R18 (focusing on wall axes and extrusion) **cannot** produce `walls_with_openings` without explicitly resolving door positions and cutting openings.  

**Inventory Requirements for Submission:**  
- `floor_slabs` (from `build_floor_slabs`)  
- `walls_with_openings` (requires `resolve_door_positions` + `cut_openings`)  
- All intermediate steps (e.g., `wall_network`, `wall_solids`) are prerequisites but not sufficient alone.  

**Note**: A single trajectory cannot confirm universal dependencies, but this pattern aligns with the task’s stated requirements.
