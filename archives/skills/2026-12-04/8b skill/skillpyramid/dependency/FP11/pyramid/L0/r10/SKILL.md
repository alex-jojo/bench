---
name: dependency-fp11-r10
description: |
  Skill: Sequential Processing for Complete Model Assembly
---

### Skill: Sequential Processing for Complete Model Assembly  
**Supported Rules**:  
1. **Wall Preparation Sequence**: To achieve a complete model, wall footprints must be built (`build_wall_footprints`) before extruding walls into solids (`extrude_walls`). This is evidenced by the trajectory where `build_wall_footprints` (step 1) precedes `extrude_walls` (step 2), and both are required for subsequent steps.  
2. **Door Integration**: Resolving door positions (`resolve_door_positions`) and cutting openings (`cut_openings`) must occur after walls are extruded. Trajectory R10 shows `resolve_door_positions` (step 3) and `cut_openings` (step 4) depend on `wall_solids` from `extrude_walls`.  
3. **Final Publication**: Publishing (`publish`) requires all artifacts (e.g., `walls_with_openings`, `floor_slabs`, `room_boundaries`) to be present. In R10, `publish` succeeds only after `cut_openings` completes.  

**Applicability**:  
- This sequence applies when starting stock includes `assembled_plan`, `wall_network`, and `split_axes` (as in R10).  
- It assumes door positions are derived from `room_boundaries` and `wall_axes` (implicit in `resolve_door_positions`).  

**Unresolved Cases**:  
- **Alternative Order**: Could `resolve_door_positions` precede `extrude_walls`? The evidence rules this out in R10, as `cut_openings` fails without `wall_solids`.  
- **Missing Steps**: If `calibrate_mosaic` or `stitch_sheets` were required, they are not used here, but the trajectory’s success does not confirm or deny their necessity.  

**Citation**: Trajectory R10 (steps 1–5) demonstrates this sequence works under the given starting stock.
