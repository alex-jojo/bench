---
name: dependency-fp12-r16
description: |
  Skill: Building Floor Slabs Requires Prior Wall Processing with Door Position Resolution
---

### Skill: Building Floor Slabs Requires Prior Wall Processing with Door Position Resolution  
**Purpose**  
Ensure floor slabs (`floor_slabs`) are constructed only after wall solids and door openings are finalized, including resolving door positions from wall network data.

**When to Use**  
When `floor_slabs` is required but missing from inventory, and `wall_solids`/`walls_with_openings` are present.  
**Inputs / Expected Context**  
- `wall_solids` (from `extrude_walls`)  
- `wall_network` (from `weld_endpoints` or `split_intersections`)  
- `room_boundaries` (from `trace_rooms`)  

**Workflow**  
1. Confirm `wall_solids` and `wall_network` are available via `inspect`.  
2. [reuse skill: resolve-door-positions | when: wall network is complete | provides: door positions for openings]  
3. Execute `cut_openings` to produce `walls_with_openings` using `door_positions`.  
4. Finally, call `build_floor_slabs` to generate `floor_slabs` after wall openings are finalized.  

**Verification**  
Check `floor_slabs` appears in `available_outputs` after `build_floor_slabs` completes.  

**Constraints / Guardrails**  
- Requires valid wall network geometry and door position data; fails if prerequisites are missing.  
- Single-use tool; cannot be repeated without voiding the workflow.  

**Output**  
`floor_slabs` for the completed floor structure.
