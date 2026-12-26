

**Skill: Sequential Processing for Floor-Plan Tasks**  
**Rules:**  
1. **Calibrate Sheets**: Always start by calibrating east and west sheets if not already present.  
2. **Stitch Sheets**: Use `stitch_sheets` to create `assembled_plan` for unified processing.  
3. **Extract Axes**: Run `extract_wall_axes` to define wall boundaries.  
4. **Split Intersections**: Use `split_intersections` to prepare axes for network formation.  
5. **Weld Endpoints**: Apply `weld_endpoints` to form `wall_network`.  
6. **Conditional Steps**:  
   - **Door Positions**: Use `resolve_door_positions` after welding endpoints.  
   - **Floor Slabs**: Run `trace_rooms` and `build_floor_slabs` after stitching.  
   - **Walls with Openings**: Execute `build_wall_footprints`, `extrude_walls`, and `cut_openings` in sequence.  
   - **Complete Model**: Combine all previous outputs (floor slabs, walls with openings, door positions) via `build_floor_slabs`, `build_wall_footprints`, and `cut_openings`.  
7. **Publish**: Submit only after all required outputs are confirmed in `available_outputs`.  

**Applicability**:  
- **Success Cases**: R01, R02, R05, R09, R11, R12, R14, R16, R18, R20 followed this sequence with correct ordering.  
- **Failure Cases**: R03, R04, R06, R07, R10, R13, R15, R17, R19 missed steps (e.g., missing `trace_rooms` for floor slabs or `cut_openings` for walls).  

**Unresolved Cases**:  
- **R03**: Failed during `cut_openings` despite having `wall_solids` but lacked `door_positions`.  
- **R10**: Attempted `build_wall_footprints` prematurely, missing `resolve_door_positions` or `trace_rooms`.  

**Key Insight**:  
The skill emphasizes **order-dependent processing** and **conditional steps** based on the required output. Missing intermediate steps (e.g., `trace_rooms` for floor slabs) or incorrect sequencing (e.g., building walls before resolving door positions) leads to rejection. Always verify `available_outputs` before publishing.