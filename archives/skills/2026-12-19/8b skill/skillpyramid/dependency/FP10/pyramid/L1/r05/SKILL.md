---
name: dependency-fp10-r05
description: |
  Sequence for creating walls with openings using reusable extrusion and cutting operations
---

### Skill: Dependency FP10 R05

**Purpose**  
Produces `walls_with_openings` by first establishing wall footprints and then reusing a standardized extrusion and cutting workflow.

**When to Use**  
When `walls_with_openings` is required and `door_positions` are available from starting stock. Requires wall footprints to be generated first.

**Inputs / Expected Context**  
- `wall_footprints` (from `build_wall_footprints`)  
- `door_positions` (from `resolve_door_positions`, available in starting stock)  

**Workflow**  
1. **Build Wall Footprints**: Execute `build_wall_footprints` to generate `wall_footprints`.  
2. **Extrude and Cut**: [reuse extrude_and_cut | when: wall_footprints | provides: walls_with_openings]  
   - This delegates extrusion (`extrude_walls`) and cutting (`cut_openings`) to the standardized skill.  

**Verification**  
Confirm `walls_with_openings` appears in `available_outputs` after the reuse operation completes. Ensure `wall_footprints` is generated before invoking the shared sequence.

**Constraints / Guardrails**  
- **Mandatory Footprints**: Cannot proceed without valid `wall_footprints` from `build_wall_footprints`.  
- **Dependency on Door Positions**: Assumes `door_positions` are pre-resolved in starting stock.  
- **No Redundancy**: Excludes non-essential steps like `split_intersections` or `weld_endpoints`.  

**Output**  
- `walls_with_openings` (from `extrude_and_cut`)
