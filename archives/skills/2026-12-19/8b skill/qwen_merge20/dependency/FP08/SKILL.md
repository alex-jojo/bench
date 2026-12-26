

# Skill: FP08 - Complete Model Assembly Workflow

## Application Procedure
1. **Create Wall Network**  
   Execute `split_intersections` → `weld_endpoints` to generate `wall_network` (required for subsequent steps).  
   - *Inventory Check*: Confirm `split_axes` and `wall_axes` are available from starting_stock.  

2. **Build Wall Footprints**  
   Run `build_wall_footprints` to produce `wall_footprints` (foundation for wall solids).  

3. **Trace Rooms**  
   Use `trace_rooms` to generate `room_boundaries` (defines room extents for floor slabs).  

4. **Extrude Walls (Conditional)**  
   If `wall_solids` are not in starting_stock:  
   - Execute `extrude_walls` to create `wall_solids` (required for openings and floor slabs).  

5. **Resolve Door Positions**  
   - *Path A (without wall solids)*: Use `resolve_door_positions` after `build_wall_footprints` and `trace_rooms` (relying on `wall_network` and `room_boundaries`).  
   - *Path B (with wall solids)*: Use `resolve_door_positions` after `extrude_walls` (requires `wall_solids`).  

6. **Cut Openings**  
   Run `cut_openings` with `wall_solids` and `door_positions` to produce `walls_with_openings`.  

7. **Build Floor Slabs**  
   Execute `build_floor_slabs` after `trace_rooms` (to ensure `room_boundaries`) and `extrude_walls` (if used).  

8. **Publish**  
   Use `publish` only when all required outputs (`floor_slabs`, `walls_with_openings`, `room_boundaries`, `assembled_plan`, `metric_mosaic`) are confirmed in inventory.  

---

## Conditional Rules
- **Wall Network Dependency**:  
  `weld_endpoints` must precede `build_wall_footprints` and `trace_rooms` to ensure a unified wall network.  
- **Floor Slab Prerequisites**:  
  `build_floor_slabs` requires `room_boundaries` (from `trace_rooms`) and either `wall_solids` (from `extrude_walls`) or `wall_footprints` (if `wall_solids` are in starting_stock).  
- **Door Positioning**:  
  `resolve_door_positions` depends on:  
  - `wall_network` and `room_boundaries` (if `wall_solids` are absent).  
  - `wall_solids` (if `extrude_walls` was executed).  
- **Openings Integration**:  
  `cut_openings` requires both `wall_solids` and `door_positions` (from `resolve_door_positions`).  
- **Publication Validation**:  
  `publish` is valid only when `floor_slabs`, `walls_with_openings`, and all room/structural artifacts are present.  

---

## Unresolved Cases
- **Alternative Door Positioning**:  
  If `wall_solids` are absent, can `resolve_door_positions` still succeed using `wall_network` and `room_boundaries`? (Supported by R01, but R07 rules out this path if `wall_solids` are required.)  
- **Extrusion Redundancy**:  
  Is `extrude_walls` mandatory if `wall_solids` are in starting_stock? (R10 suggests it can be skipped, but R09 confirms it is required for `cut_openings`.)  
- **Room Boundaries Bypass**:  
  Can `room_boundaries` be inferred from `assembled_plan` or `metric_mosaic` instead of `trace_rooms`? (Untested in this instance.)  
- **Fragment Calibration**:  
  Are `calibrate_east_sheet`/`calibrate_west_sheet` required if `assembled_plan` and `metric_mosaic` are already aligned? (R10/R16 suggest they are not needed here.)  

---

## Evidence-Based Exceptions
- **Failed Publication (R03/R08)**:  
  `floor_slabs` is explicitly required for `complete_model`. Omitting `build_floor_slabs` invalidates the deliverable.  
- **Door Position Failure (R11/R14)**:  
  `resolve_door_positions` requires `walls_with_openings` (from `cut_openings`) to function.  
- **Wall Solids Dependency (R09/R17)**:  
  `cut_openings` cannot proceed without `wall_solids` (even if `wall_footprints` are present).  

---

## Notes
- **Tool Redundancy**:  
  `split_intersections` and `extract_wall_axes` are not required if `wall_network` is already available from starting_stock.  
- **Parallel Processing**:  
  Calibration tools (`calibrate_east_sheet`, `calibrate_west_sheet`) are not needed in this instance due to pre-aligned `assembled_plan` and `metric_mosaic`.  
- **Generalization Limitations**:  
  This skill applies to FP08’s specific inventory and tool availability. Variations in starting_stock may require adjustments (e.g., adding `stitch_sheets` for fragmented plans).  

--- 

This skill synthesizes all 20 source rules into a structured, conditional workflow, preserving distinct cases and unresolved dependencies while ensuring compliance with the observed trajectory.