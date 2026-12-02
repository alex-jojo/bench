---
name: dependency-fp10-r18
description: |
  Skill: Sequential Processing for Walls with Openings
---

### Skill: Sequential Processing for Walls with Openings  
**Supported Rules**:  
1. **Build Wall Footprints First**: `build_wall_footprints` must precede `extrude_walls` to generate `wall_solids` (observed in trajectory R18, step 1–2).  
2. **Resolve Door Positions Before Cutting**: `resolve_door_positions` (step 3) is required to determine opening locations, which feeds into `cut_openings` (step 4) to produce `walls_with_openings`.  
3. **Dependence on Starting Stock**: The starting_stock includes `wall_network` and `split_axes`, but the trajectory prioritizes `build_wall_footprints` and `extrude_walls`, suggesting these steps are mandatory for this instance.  

**Applicability**:  
- Valid for instances requiring `walls_with_openings` where `wall_footprints` and `door_positions` are not preexisting.  
- Assumes `assembled_plan` and `metric_mosaic` (from starting_stock) are already calibrated for alignment.  

**Unresolved Cases**:  
- **Alternative Path**: Could `wall_solids` be generated without `build_wall_footprints` (e.g., using `wall_network`)? Trajectory R18’s success does not rule this out, as `wall_network` was present but unused.  
- **Order Flexibility**: Could `resolve_door_positions` be reordered before `extrude_walls`? The trajectory’s sequence is validated, but other orders might work in different contexts.  

**Citation**: Trajectory R18 (steps 1–5) confirms the sequence’s validity. A single example cannot establish universal rules, but this instance supports the necessity of `build_wall_footprints` and `resolve_door_positions` in this workflow.
