---
name: dependency-fp11-r05
description: |
  Provisional Skill: Wall Openings Workflow
---

### Provisional Skill: Wall Openings Workflow  
**Rule:** To deliver walls with scheduled openings, perform the sequence:  
1. **Build wall footprints** (`build_wall_footprints`) to establish foundational wall geometry.  
2. **Extrude walls** (`extrude_walls`) into full-height solids using the footprints.  
3. **Resolve door positions** (`resolve_door_positions`) to determine opening locations.  
4. **Cut openings** (`cut_openings`) into wall solids using resolved door positions.  
5. **Publish** the result (`publish`) once `walls_with_openings` is confirmed.  

**Applicability:** This sequence is valid when the starting inventory includes `assembled_plan`, `wall_network`, and calibration outputs like `east_metric`/`west_metric`, but lacks `walls_with_openings`.  

**Observations:**  
- The trajectory (R05) confirms that `walls_with_openings` is achieved by sequentially applying these steps, with each intermediate output (e.g., `wall_solids`, `door_positions`) being required for the next.  
- The process score increases linearly, validating each step’s necessity.  

**Unresolved Cases:**  
- **Alternative paths:** Could `cut_openings` be applied without `resolve_door_positions`? The evidence rules this out, as `door_positions` is explicitly required for `cut_openings` (step 3 → step 4).  
- **Redundant steps:** The starting inventory includes `wall_network` and `split_axes`, but they are not used in this workflow, leaving their role unresolved.  

**Caveat:** This sequence is provisional and assumes the presence of calibration outputs (`east_metric`, `west_metric`) and an assembled plan (`assembled_plan`). Variations in starting stock may require adjustments.
