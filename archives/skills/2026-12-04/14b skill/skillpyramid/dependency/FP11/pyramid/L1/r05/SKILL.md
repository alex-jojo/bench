---
name: dependency-fp11-r05
description: |
  Provisional Skill: Wall Opening Workflow
---

### Provisional Skill: Wall Opening Workflow

**Supported Rule**:  
To deliver `walls_with_openings`, **build_wall_footprints** → **extrude_walls** → **resolve_door_positions** → **cut_openings** is a valid sequence. This workflow confirms that wall footprints must be generated, extruded into solids, door positions resolved, and then openings cut.  

**Applicability**:  
- **Starting Stock**: Requires `assembled_plan` and `wall_network` (present in FP11-R05).  
- **Dependencies**: `extrude_walls` depends on `wall_footprints`; `cut_openings` depends on `wall_solids` and `door_positions`.  

**Unresolved Cases**:  
- Untested: Whether `resolve_door_positions` could be reordered with `extrude_walls` (e.g., resolving positions before extrusion).  
- Evidence rules out: Using `cut_openings` without prior `wall_solids` (trajectory R05 failed if this were attempted).  

**Cited Trajectory**: FP11-R05 (successful outcome).  

**Alternative Explanations**:  
Other sequences (e.g., using `stitch_sheets` or `trace_rooms` first) might be valid but were not tested in this instance.  
[reuse skill: generate-room-boundaries | when: wall_network available | provides: room_boundaries]
