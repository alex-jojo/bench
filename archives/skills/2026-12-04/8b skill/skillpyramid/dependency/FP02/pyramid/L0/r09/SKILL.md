---
name: dependency-fp02-r09
description: |
  Provisional Skill:
---

### Provisional Skill:  
**Sequence of Operations for Complete Model Assembly**  
- **Supported Rule**: If the starting inventory includes `assembled_plan`, `metric_mosaic`, `split_axes`, `wall_axes`, `wall_footprints`, and `wall_network`, then the following sequence reliably produces a complete model:  
  1. `extrude_walls` → generates `wall_solids` (required for `cut_openings`).  
  2. `resolve_door_positions` → produces `door_positions` (needed for `cut_openings`).  
  3. `cut_openings` → creates `walls_with_openings` (integrates door placements).  
  4. `trace_rooms` → generates `room_boundaries` (defines spatial divisions).  
  5. `build_floor_slabs` → produces `floor_slabs` (completes floor structure).  
  6. `publish` → finalizes the deliverable.  

**Observations**:  
- The trajectory (R09) confirms this sequence works under the given starting stock, with no irreversible failures.  
- `wall_solids` must precede `cut_openings` (dependency rule).  
- `trace_rooms` is performed after `cut_openings`, suggesting room boundaries are defined post-opening adjustments.  

**Unresolved Cases**:  
- **Alternative Order**: Could `trace_rooms` be executed earlier? The evidence does not test this, so it remains untested.  
- **Redundancy**: `split_axes` and `wall_axes` are both present in starting stock; their roles in the sequence are not explicitly analyzed.  
- **Tool Dependencies**: The necessity of `metric_mosaic` for calibration is implied but not explicitly validated in this instance.  

**Caveat**: This sequence is provisional and applies only to the recorded conditions. Variations may exist, but they are not ruled out by this single example.
