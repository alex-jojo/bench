

### Reusable Skill for Floor-Plan Work Orders

**Rule 1: Assemble Drawing Fragments**  
- **When**: Starting stock includes `source_sheets` but lacks `assembled_plan`.  
- **Action**: Run `stitch_sheets` (requires `east_metric` and `west_metric` from `calibrate_east_sheet`/`calibrate_west_sheet`).  
- **Observation**: `assembled_plan` becomes available.  
- **Counterexample**: Trajectory R06 failed to publish `floor_slabs` because `stitch_sheets` was not executed first.  

**Rule 2: Extract and Process Wall Geometry**  
- **When**: `assembled_plan` is available.  
- **Sequence**:  
  1. `extract_wall_axes` → `split_intersections` → `weld_endpoints` (produces `wall_network`).  
- **Observation**: Enables room boundary detection (`trace_rooms`) and door position resolution.  
- **Counterexample**: Trajectory R13 failed to publish `door_positions` because `weld_endpoints` was skipped.  

**Rule 3: Deliver Door Positions**  
- **When**: `wall_network` is available.  
- **Action**: Run `resolve_door_positions`.  
- **Observation**: `door_positions` becomes available.  
- **Counterexample**: Trajectory R07 failed because `split_intersections` was missing before `resolve_door_positions`.  

**Rule 4: Deliver Floor Slabs**  
- **When**: `wall_network` is available.  
- **Sequence**:  
  1. `trace_rooms` (requires `wall_network`) → `build_floor_slabs`.  
- **Observation**: `floor_slabs` becomes available.  
- **Counterexample**: Trajectory R03 failed to publish `complete_model` because `trace_rooms` was omitted.  

**Rule 5: Deliver Walls with Openings**  
- **When**: `wall_network` is available.  
- **Sequence**:  
  1. `build_wall_footprints` → `extrude_walls` (produces `wall_solids`) → `resolve_door_positions` → `cut_openings`.  
- **Observation**: `walls_with_openings` becomes available.  
- **Counterexample**: Trajectory R04 failed because `extrude_walls` and `cut_openings` were skipped.  

**Rule 6: Publish Final Deliverables**  
- **When**: All required outputs (`door_positions`, `floor_slabs`, `walls_with_openings`) are confirmed in `available_outputs`.  
- **Action**: Use `publish`.  
- **Counterexample**: Trajectory R03 failed to publish `complete_model` because `floor_slabs` and `walls_with_openings` were incomplete.  

**Unresolved Alternatives**:  
- `calibrate_east_sheet`/`calibrate_west_sheet` can be reordered if `source_sheets` is present.  
- `trace_rooms` and `build_floor_slabs` are optional for `walls_with_openings` but mandatory for `floor_slabs`.  

**Key Dependency Chains**:  
- `door_positions`: `stitch_sheets` → `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `resolve_door_positions`.  
- `floor_slabs`: Add `trace_rooms` → `build_floor_slabs` to the above chain.  
- `walls_with_openings`: Replace `resolve_door_positions` with `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings`.  

**Publication Requirements**:  
- `door_positions`: Requires `door_positions` in `available_outputs`.  
- `floor_slabs`: Requires `floor_slabs` in `available_outputs`.  
- `walls_with_openings`: Requires `walls_with_openings` in `available_outputs`.  
- `complete_model`: Requires all three outputs (`door_positions`, `floor_slabs`, `walls_with_openings`).  

**Note**: Publication fails if any required output is missing, even if other steps are completed (e.g., R03, R04).