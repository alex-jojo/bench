

### Skill: Floor-Plan Processing Workflow  
**Supported Rules**  
1. **Stitch Sheets First**: Begin with `stitch_sheets` to align fragments (`assembled_plan`) if `source_sheets` and metric calibrations (`east_metric`, `west_metric`) are present.  
2. **Extract and Split Axes**: Use `extract_wall_axes` followed by `split_intersections` to create `split_axes` for wall network preparation.  
3. **Weld Endpoints**: Apply `weld_endpoints` to form `wall_network` from axes and split axes.  
4. **Build Wall Footprints**: Use `build_wall_footprints` to generate `wall_footprints` for extrusion.  
5. **Trace Rooms**: Run `trace_rooms` to identify `room_boundaries` before creating floor slabs.  
6. **Resolve Door Positions**: If door openings are required, use `resolve_door_positions` to get `door_positions` before `cut_openings`.  
7. **Extrude Walls**: Use `extrude_walls` to create `wall_solids` from footprints.  
8. **Build Floor Slabs**: Apply `build_floor_slabs` after room boundaries are traced.  
9. **Cut Openings**: Use `cut_openings` on walls with resolved door positions to produce `walls_with_openings`.  

**Applicability**  
- **For `floor_slabs`**: Follow steps 1–5, then 8.  
- **For `walls_with_openings`**: Follow steps 1–4, 6–7, then 9.  
- **For `door_positions`**: Skip steps 1–5, use 6 directly.  

**Unresolved Cases**  
- **Missing Metrics**: If `east_metric`/`west_metric` are absent, `stitch_sheets` fails (e.g., R05).  
- **Incomplete Wall Networks**: Skipping `split_intersections` or `weld_endpoints` may prevent `wall_network` (e.g., R04).  
- **Overlapping Dependencies**: Some trajectories (e.g., R02) fail due to missing `door_positions` before `cut_openings`.  

**Counterexamples**  
- **R02**: Missed `resolve_door_positions`, leading to rejected `complete_model`.  
- **R07**: Published prematurely without resolving door positions, causing rejection.  
- **R05**: Failed `trace_rooms` due to missing `wall_network`.  

**Key Insight**  
The workflow prioritizes aligning fragments, structuring walls, and resolving spatial relationships before finalizing outputs. Always verify intermediate outputs (e.g., `wall_network`, `room_boundaries`) before proceeding to avoid irreversible failures.