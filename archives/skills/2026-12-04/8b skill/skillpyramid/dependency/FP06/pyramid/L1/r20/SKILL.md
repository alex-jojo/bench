---
name: dependency-fp06-r20
description: |
  Sequential Construction of Floor-Plan Elements with Prerequisite Validation
---

### Provisional Skill: Sequential Construction of Floor-Plan Elements  
**Supported Rules**:  
1. **Wall Footprints → Wall Solids → Openings → Rooms → Floors**: The trajectory demonstrates that building wall footprints (`build_wall_footprints`) must precede extruding walls (`extrude_walls`), which in turn must precede cutting openings (`cut_openings`). Tracing rooms (`trace_rooms`) and building floor slabs (`build_floor_slabs`) follow as downstream steps. This sequence ensures walls are solidified before openings are cut and rooms are defined.  
2. **Publishing Dependency**: The `publish` tool requires all artifacts (`complete_model`) to be in the inventory, validated by the final step in trajectory R20.  

**Applicability**:  
- Valid for cases where starting_stock includes `assembled_plan`, `door_positions`, `split_axes`, and `wall_axes` (as in R20).  
- Assumes wall solids and openings are critical for defining room boundaries and floor slabs.  

**Unresolved Cases**:  
- **Alternative Sequences**: The evidence does not rule out other valid sequences (e.g., tracing rooms before extruding walls).  
- **Missing Inputs**: If `wall_solids` or `door_positions` are absent, steps like `cut_openings` or `trace_rooms` would fail, but this was not tested in R20.  

**Citations**:  
- Trajectory R20: Steps 1–6 confirm the sequence works under the given starting_stock.  
- Observations: All steps completed without irreversible failures, validating the dependency chain.  

**Preserved Alternatives**:  
- The order of `split_intersections` or `weld_endpoints` (not used in R20) might affect wall network integrity but is not tested here.  
- `calibrate_east_sheet`/`calibrate_west_sheet` (unused in R20) could influence metric alignment but are not required for the observed workflow.

## Workflow
1. Confirm `wall_solids` exists via `extrude_walls`.  
2. [reuse skill: validate-door-prerequisites | when: need door positions | provides: door_positions]  
3. Confirm `assembled_plan` exists via `stitch_sheets`.  
4. Execute `cut_openings` to generate `walls_with_openings`.  
5. Execute `trace_rooms` to identify room boundaries.  
6. Execute `build_floor_slabs` to complete the model.  

## Verification  
Check that `door_positions` is produced only after both prerequisites are confirmed, and that `walls_with_openings`, `room_boundaries`, and `floor_slabs` are generated in sequence.

## Constraints / Guardrails  
- Fails if `wall_solids` or `assembled_plan` is missing.  
- Cannot be used independently without prerequisite tools.  
- Requires `door_positions` to be resolved via the dependency skill before proceeding to `cut_openings`.
