

```markdown
# Floor-Plan Construction Skill for FP03

## Application Procedure
1. **Calibrate Fragments**: Execute `calibrate_east_sheet` and `calibrate_west_sheet` to prepare metric-aligned fragments.  
2. **Stitch Sheets**: Use `stitch_sheets` to assemble the plan into `assembled_plan`.  
3. **Extract Wall Axes**: Run `extract_wall_axes` to generate `wall_axes`.  
4. **Split Axes**: Apply `split_intersections` to refine wall data into `split_axes`.  
5. **Weld Endpoints**: Use `weld_endpoints` to create a coherent wall network (`wall_network`).  
6. **Trace Rooms**: Execute `trace_rooms` to identify room boundaries (`room_boundaries`).  
7. **Build Floor Slabs**: Call `build_floor_slabs` using `room_boundaries` to generate `floor_slabs`.  
8. **Extrude Walls**: Run `extrude_walls` to produce `wall_solids`.  
9. **Resolve Door Positions**: Use `resolve_door_positions` to determine opening locations (`door_positions`).  
10. **Cut Openings**: Apply `cut_openings` with `door_positions` and `wall_solids` to create `walls_with_openings`.  
11. **Publish**: Submit via `publish` only when all deliverables (`floor_slabs`, `walls_with_openings`, `room_boundaries`, `assembled_plan`) are confirmed in inventory.

## Conditional Rules
- **Calibration First**: `calibrate_east_sheet` and `calibrate_west_sheet` must precede `stitch_sheets` to ensure metric alignment.  
- **Axis Preparation**: `split_intersections` is required before `weld_endpoints` to resolve wall crossings.  
- **Room Boundaries Dependency**: `trace_rooms` must complete before `build_floor_slabs` and `resolve_door_positions`.  
- **Wall Solids Prerequisite**: `extrude_walls` must succeed before `cut_openings` to generate `wall_solids`.  
- **Door Position Sequence**: `resolve_door_positions` must follow `trace_rooms` and `weld_endpoints` to align openings with room boundaries.  
- **Publish Validation**: `publish` is valid only when `floor_slabs`, `walls_with_openings`, `room_boundaries`, and `assembled_plan` are all present.  

## Unresolved Cases
- **Alternative Calibration Paths**: If `assembled_plan` is pre-validated, `calibrate_east_sheet`/`calibrate_west_sheet` may be bypassed, but this is untested in FP03.  
- **Room Boundary Bypass**: If `room_boundaries` are inferred from `wall_network` (e.g., via unlisted tools), `trace_rooms` might be skipped, though FP03’s trajectory rules this out.  
- **Door Position Redundancy**: If `door_positions` are derived from `assembled_plan` or `wall_network` (via unlisted tools), `resolve_door_positions` could be redundant, but FP03’s failure confirms its necessity.  
- **Wall Solid Dependency**: If `wall_solids` are pre-existing in starting_stock, `extrude_walls` might be skipped, but FP03’s trajectory requires it.  

## Notes
- **Single-Use Constraints**: Repeating steps (e.g., `weld_endpoints`) after success voids the candidate.  
- **Inventory-Driven Workflow**: All steps depend on prior outputs; missing inputs (e.g., untraced rooms) block subsequent actions.  
- **Tool-Specific Dependencies**: `cut_openings` requires `wall_solids` and `door_positions`; no alternative methods are confirmed in FP03.  
- **Final Validation**: `publish` is irreversible and requires all deliverables to be present in `available_outputs`.  
```