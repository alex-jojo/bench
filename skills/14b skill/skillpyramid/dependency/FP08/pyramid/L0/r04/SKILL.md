---
name: dependency-fp08-r04
description: |
  Provisional Skill: **Extrude walls to generate solids, then cut openings using door positions to produce `walls_with_openings`**
---

### Provisional Skill: **Extrude walls to generate solids, then cut openings using door positions to produce `walls_with_openings`**

#### Observations:
- **Required Output**: `walls_with_openings` (target of work order).
- **Starting Stock**: Includes `wall_footprints` (input for `extrude_walls`) and `door_positions` (output of `resolve_door_positions`).
- **Missing Steps in Trajectory R04**:
  - `extrude_walls` (needed to generate `wall_solids` from `wall_footprints`).
  - `cut_openings` (requires `wall_solids` and `door_positions` to produce `walls_with_openings`).
- **Publication Failure**: Attempted to submit before `walls_with_openings` was generated, confirming that this output is required for acceptance.

#### Applicability:
- **Supported Rule**: To deliver `walls_with_openings`, first generate `wall_solids` via `extrude_walls` (using `wall_footprints`), then apply `cut_openings` with `door_positions`.
- **Untested Possibility**: Could `trace_rooms` or `build_floor_slabs` be redundant here? (Not ruled out, but unrelated to the direct path to `walls_with_openings`.)
- **Evidence-Ruled-Out**: Direct submission without `walls_with_openings` is invalid (as seen in R04's rejected publication).

#### Unresolved Cases:
- Whether `resolve_door_positions` must precede `cut_openings` (assumed here but not explicitly validated in this trajectory).
