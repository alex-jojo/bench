---
name: dependency-fp03-r19
description: |
  Provisional Skill: Completing a Floor-Plan Model Requires Sequential Calibration, Axis Processing, and Wall Extrusion
---

### Provisional Skill: Completing a Floor-Plan Model Requires Sequential Calibration, Axis Processing, and Wall Extrusion  

**Supported Rules:**  
1. **Calibration of Fragments:** To assemble a coherent plan, both east and west fragments must be calibrated (`calibrate_east_sheet`, `calibrate_west_sheet`) and stitched (`stitch_sheets`). This establishes a common metric frame for subsequent operations.  
2. **Axis Network Construction:** Wall axes must be extracted (`extract_wall_axes`), split at intersections (`split_intersections`), and welded into a network (`weld_endpoints`) to form a continuous wall structure.  
3. **Wall Development:** Wall footprints (`build_wall_footprints`) must be extruded into full-height solids (`extrude_walls`) to create valid wall geometry.  
4. **Door Integration:** Scheduled openings require resolving door positions in model coordinates (`resolve_door_positions`) and cutting them into wall solids (`cut_openings`).  
5. **Floor Integration:** Floor slabs (`build_floor_slabs`) must be constructed to complete the model.  

**Workflow**  
1. [reuse skill: trace-rooms | when: wall_network is formed | provides: room boundaries]  
2. Invoke `calibrate_east_sheet`, `calibrate_west_sheet`, and `stitch_sheets` to align fragments.  
3. Extract wall axes with `extract_wall_axes`, split intersections using `split_intersections`, and weld endpoints into a network via `weld_endpoints`.  
4. Build wall footprints with `build_wall_footprints` and extrude them into solids using `extrude_walls`.  
5. Resolve door positions in model coordinates with `resolve_door_positions` and cut openings into walls via `cut_openings`.  
6. Construct floor slabs with `build_floor_slabs` to finalize the model.  

**Verification**  
Confirm `room_boundaries`, `wall_network`, `wall_solids`, `walls_with_openings`, and `floor_slabs` are listed in `available_outputs` after execution.  

**Constraints / Guardrails**  
- Requires a valid `wall_network` input for `trace_rooms`; fails if walls are disconnected or incomplete.  
- Cannot be reapplied to the same wall network once `trace_rooms` is executed.  
- All downstream operations depend on successful completion of `trace_rooms` and `wall_network` formation.  

**Output**  
`complete_model` - A fully assembled floor-plan model with calibrated fragments, axis networks, extruded walls, door openings, and floor slabs.
