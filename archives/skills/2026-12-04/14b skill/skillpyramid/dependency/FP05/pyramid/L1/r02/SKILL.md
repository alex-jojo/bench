---
name: dependency-fp05-r02
description: |
  Provisional Skill: **Room Floor Slab Workflow** (delegates wall network preparation)
---

### Provisional Skill: **Room Floor Slab Workflow**

**Supported Rules**  
- **Sequence Requirement**: To produce `floor_slabs`, the following steps are required in this order:  
  1. `stitch_sheets` (to assemble fragments into `assembled_plan`)  
  2. [reuse skill: wall-network-preparation | when: generating wall_network | provides: connected wall network]  
  3. `build_wall_footprints` (to create `wall_footprints`)  
  4. `trace_rooms` (to identify `room_boundaries`)  
  5. `build_floor_slabs` (final output).  

**Applicability**  
- This sequence is valid when starting with `east_metric`, `west_metric`, and `source_sheets` (as in this instance).  
- `calibrate_east_sheet`/`calibrate_west_sheet` are **not required** here, as their outputs (`east_metric`, `west_metric`) were already present in `starting_stock`.  

**Unresolved Cases**  
- **Untested Possibility**: Could `calibrate_east_sheet`/`calibrate_west_sheet` be omitted if `east_metric`/`west_metric` are already available? (This instance confirms it is possible, but no evidence rules out other scenarios where calibration might be mandatory.)  
- **Alternative Paths**: Reordering independent steps (e.g., `split_intersections` before `weld_endpoints`) is untested here but not explicitly ruled out by the observations.  

**Observations**  
- Trajectory **R02** confirms success with this sequence, but a single example cannot establish universal rules.  
- `trace_rooms` must precede `build_floor_slabs` (as `room_boundaries` is a prerequisite for floor slabs).  

**Note**: Always verify `available_outputs` via `inspect` before reusing prior steps to avoid voiding the candidate.

--- 

## Constraints / Guardrails (updated)
- **Reuse Dependency**: `wall-network-preparation` must be executed before `build_wall_footprints` and `trace_rooms`  
- **Single-Use Processing**: Cannot rerun `stitch_sheets` or `wall-network-preparation` after completion  
- **Input Validation**: Requires valid `assembled_plan` (from `stitch_sheets`) and aligned `east_metric`/`west_metric` for wall network coherence
