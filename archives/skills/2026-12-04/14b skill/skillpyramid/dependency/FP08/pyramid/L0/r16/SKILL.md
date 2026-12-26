---
name: dependency-fp08-r16
description: |
  Provisional Skill: Floor-Plan Model Completion Workflow
---

### Provisional Skill: Floor-Plan Model Completion Workflow

**Supported Rules**  
- **Extrude walls** (`extrude_walls`) must precede **cutting openings** (`cut_openings`) to generate `wall_solids`, which are required for door positioning and final wall modification.  
- **Trace rooms** (`trace_rooms`) is necessary to define `room_boundaries` before building floor slabs (`build_floor_slabs`), ensuring spatial coherence.  
- **Resolve door positions** (`resolve_door_positions`) must occur after `wall_solids` are available but before `cut_openings` to align openings with model coordinates.  
- **Publish** (`publish`) is valid only when `floor_slabs` and `walls_with_openings` are confirmed in inventory, alongside pre-existing `assembled_plan` and `metric_mosaic` from starting stock.  

**Applicability**  
This sequence applies to tasks requiring a complete floor-plan model with rooms, floors, and scheduled door openings. Pre-existing components (`assembled_plan`, `wall_network`, etc.) in starting stock eliminate redundant steps like calibration or sheet stitching.  

**Unresolved Cases**  
- No evidence confirms whether `split_axes` or `wall_axes` influence the workflow, though they were present in starting stock.  
- Alternative orders (e.g., `trace_rooms` after `cut_openings`) are untested but not ruled out by this trajectory.  

**Trajectory Evidence**  
- **R16** successfully used `extrude_walls` → `trace_rooms` → `build_floor_slabs` → `resolve_door_positions` → `cut_openings` → `publish` with no voided candidates.  
- Submission was blocked until `walls_with_openings` and `floor_slabs` were confirmed.  

**Untested Possibility**  
Whether `calibrate_east_sheet`/`calibrate_west_sheet` could be omitted if `metric_mosaic` is already validated in starting stock.  

**Evidence-Ruled-Out Cases**  
- Repeating operations (e.g., re-running `extrude_walls`) is invalid, as confirmed by the irreversible failure condition in instructions.
