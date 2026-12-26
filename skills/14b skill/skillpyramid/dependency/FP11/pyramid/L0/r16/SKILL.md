---
name: dependency-fp11-r16
description: |
  Provisional Skill: Wall Model Construction Workflow
---

### Provisional Skill: Wall Model Construction Workflow

**Supported Rule**:  
To deliver `walls_with_openings`, execute the sequence:  
`build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` → `publish`.  

**Applicability**:  
- **Observations from R16**:  
  - Starting stock included `assembled_plan`, `wall_network`, and `split_axes`, but `wall_footprints` were missing.  
  - `build_wall_footprints` was required to generate `wall_footprints`, which enabled `extrude_walls` to produce `wall_solids`.  
  - `resolve_door_positions` depended on `wall_solids` (via `extrude_walls`) to locate openings, which fed into `cut_openings` for final output.  
  - Submission via `publish` succeeded only after `walls_with_openings` was confirmed in inventory.  

**Untested Possibilities vs. Ruled-Out Cases**:  
- **Untested**: Whether alternative sequences (e.g., reordering `split_intersections` or `trace_rooms`) could reduce calls.  
- **Ruled Out**:  
  - Reusing `wall_footprints` from starting_stock (not present here).  
  - Skipping `resolve_door_positions` (required for `cut_openings` input).  
  - Publishing before `walls_with_openings` was confirmed (would void the candidate).  

**Reservations**:  
This rule applies to this instance’s specific starting_stock and dependencies. Other cases may require different steps (e.g., if `wall_footprints` were pre-supplied). Always verify `required_output` dependencies via `inspect` before proceeding.  

**Cited Trajectory**: R16 (task_success: true).
