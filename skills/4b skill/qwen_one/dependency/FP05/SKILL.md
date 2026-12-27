

### Skill: Sequential Processing for Floor-Plan Deliverables  
**Rules and Applicability**:  
1. **Calibrate Sheets**: Always start with calibrating east and west sheets (`calibrate_east_sheet`, `calibrate_west_sheet`) to generate `east_metric` and `west_metric`, which are prerequisites for stitching.  
2. **Stitch Sheets**: Use `stitch_sheets` to create `assembled_plan` after calibration.  
3. **Extract Axes**: Follow with `extract_wall_axes` to derive `wall_axes`, critical for wall network construction.  
4. **Split Intersections**: Use `split_intersections` to generate `split_axes` for accurate axis alignment.  
5. **Weld Endpoints**: Apply `weld_endpoints` to form `wall_network`, ensuring wall connectivity.  
6. **Build Wall Footprints**: Use `build_wall_footprints` if required for room boundary analysis.  
7. **Trace Rooms**: Execute `trace_rooms` to identify `room_boundaries` when floor slabs are needed.  
8. **Extrude Walls**: Use `extrude_walls` to generate `wall_solids` for wall modeling.  
9. **Resolve Door Positions**: Apply `resolve_door_positions` to produce `door_positions` for door-related deliverables.  
10. **Cut Openings**: Use `cut_openings` to create `walls_with_openings` when required.  
11. **Build Floor Slabs**: Use `build_floor_slabs` after tracing rooms to generate `floor_slabs`.  

**Unresolved Cases**:  
- **Incomplete Sequences**: Trajectories like **R03** failed because missing steps (e.g., `trace_rooms`, `build_floor_slabs`) left the required `complete_model` unfulfilled.  
- **Incorrect Order**: **R10** failed due to premature publishing before `trace_rooms`, highlighting the need for strict step ordering.  
- **Redundant Steps**: Some trajectories (e.g., **R01**) skipped steps like `build_wall_footprints` or `extrude_walls` when the target was only `door_positions`, demonstrating flexibility in step selection based on deliverables.  

**Validation**:  
- **Success**: Trajectories **R01, R02, R06, R09, R11, R12, R14, R16, R18** succeeded by strictly following required steps and ensuring all intermediate outputs were present before publishing.  
- **Failure**: Trajectories **R03, R04, R05, R07, R08, R10, R13, R15, R17, R19** failed due to missing steps, premature publishing, or incorrect order, emphasizing the importance of adhering to the dependency chain.  

**Conclusion**: The skill requires inferring the correct sequence of tools based on the target deliverable, ensuring all prerequisites are met, and avoiding redundant or premature steps. Resolved cases follow a standardized workflow, while unresolved cases highlight the need for strict adherence to step dependencies.