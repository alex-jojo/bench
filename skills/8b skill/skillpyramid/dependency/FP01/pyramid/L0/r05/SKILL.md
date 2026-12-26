---
name: dependency-fp01-r05
description: |
  Skill: Wall Openings Workflow
---

### Skill: Wall Openings Workflow  
**Supported Rule**: To produce `walls_with_openings`, the sequence `build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings` is required. This is inferred from the successful trajectory where each step's output was a prerequisite for the next.  

**Applicability**:  
- **Confirmed**: The order of operations is critical. For example, `resolve_door_positions` (step 3) must precede `cut_openings` (step 4) to locate openings in model coordinates.  
- **Unresolved**: The trajectory does not address alternative paths (e.g., using `split_intersections` or `weld_endpoints` before `extrude_walls`). These tools may or may not be relevant depending on the starting stock.  

**Excluded Possibilities**:  
- **Rules Out**: Skipping `resolve_door_positions` (e.g., attempting `cut_openings` directly on `wall_solids`) would fail, as evidenced by the irreversible failure in step 3 if this step were omitted.  
- **Untested**: The role of `stitch_sheets` or `calibrate_mosaic` in this workflow is not addressed, as they were not used in the successful trajectory.  

**Limitation**: This rule applies to the specific instance where `starting_stock` included `wall_network` and `room_boundaries`, which may not generalize to all scenarios. A single example cannot confirm that this sequence is universally required.  

**Citation**: Trajectory `R05` (FP01) demonstrates the sequence leading to `walls_with_openings` with `task_success`: true.
