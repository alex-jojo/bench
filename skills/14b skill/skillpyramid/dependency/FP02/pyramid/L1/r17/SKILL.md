---
name: dependency-fp02-r17
description: |
  Provisional Skill: Floor-Plan Model Assembly with Reused Wall-Opening Fabrication
---

### Provisional Skill: Floor-Plan Model Assembly

**Supported Rule**:  
To deliver a complete floor-plan model with rooms and walls including door openings, **build wall footprints** → [reuse skill: generate-walls-with-openings | when: wall_solids and door_positions available | provides: walls_with_openings] → **trace rooms** → **build floor slabs** is a valid sequence when starting with `assembled_plan`, `door_positions`, and `wall_network` in the inventory. This sequence ensures all required artifacts (`walls_with_openings`, `room_boundaries`, `floor_slabs`) are produced before submission.

**Applicability**:  
- **Observations**: Trajectory R17 confirmed that these steps completed the deliverable with `publish` acceptance. The starting stock included `assembled_plan`, `door_positions`, and `wall_network`, which are prerequisites for `extrude_walls` (via `generate-walls-with-openings`) and `cut_openings` (via `generate-walls-with-openings`).  
- **Dependencies**: `generate-walls-with-openings` requires `wall_network` (for `extrude_walls`) and `door_positions` (for `resolve_door_positions`). `trace_rooms` depends on `wall_axes` (already in starting stock).  

**Unresolved Cases**:  
- **Untested Possibilities**: Alternative sequences (e.g., `stitch_sheets` → `calibrate_mosaic` first) might also work if starting stock differs.  
- **Evidence-Ruled-Out Cases**: Repeating operations (e.g., re-running `build_wall_footprints`) would void the candidate, as confirmed by the "single-use" rule in the context.  

**Caveats**:  
This rule applies only to instances where `assembled_plan`, `door_positions`, and `wall_network` are pre-existing. Other starting stocks may require `stitch_sheets` or `calibrate_east/west_sheet` first.  

**Trajectory Reference**:  
- R17: Steps 1–6 confirmed the sequence, with `process_score` reaching 1.0 upon successful `publish`.
