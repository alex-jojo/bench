---
name: dependency-fp04-r20
description: |
  Skill: Sequential Processing for Wall Openings
---

### Skill: Sequential Processing for Wall Openings  
**Supported Rule**: To produce `walls_with_openings`, the operations `extrude_walls` (to generate `wall_solids`) and `resolve_door_positions` (to derive `door_positions`) must precede `cut_openings`. This sequence ensures wall solids and opening coordinates are available for the cutting operation.  
**Applicability**: Valid for cases where door positions are determined via `resolve_door_positions` and walls require extrusion into solids.  
**Unresolved Case**: If door positions could be resolved independently of wall extrusion (e.g., from pre-existing data), this sequence might not be required. However, the evidence from trajectory R20 rules out such an alternative in this instance.  
**Citation**: Trajectory R20 shows `extrude_walls` → `resolve_door_positions` → `cut_openings` successfully produces `walls_with_openings`. Alternative orders (e.g., resolving doors first) were not tested here.
