

**Skill: Sequential Processing for Floor-Plan Deliverables**  
**Rules and Applicability:**  
1. **Stitch Sheets First**: Begin with `stitch_sheets` to assemble fragments (required for subsequent axis extraction and wall network creation).  
   - **Applicable in**: R01, R03, R06, R10, R12, R13, R14, R16, R18.  
   - **Counterexample**: R05 failed to trace rooms after skipping stitching, leading to a void.  

2. **Extract Wall Axes**: Follow stitching with `extract_wall_axes` to define structural boundaries.  
   - **Applicable in**: R01, R03, R06, R12, R14.  
   - **Counterexample**: R07 skipped extraction, leading to incomplete data.  

3. **Split Intersections and Weld Endpoints**: Use `split_intersections` and `weld_endpoints` to form a coherent wall network.  
   - **Applicable in**: R01, R06, R12, R14.  
   - **Counterexample**: R05 failed to weld endpoints, causing a void.  

4. **Build Wall Footprints and Trace Rooms**: Construct footprints (`build_wall_footprints`) and trace rooms (`trace_rooms`) to define spatial boundaries.  
   - **Applicable in**: R01, R03, R06, R12, R13, R14, R16, R18.  
   - **Counterexample**: R02 skipped tracing rooms, leading to incomplete door resolution.  

5. **Conditional Steps for Deliverables**:  
   - **Floor Slabs**: Use `build_floor_slabs` after tracing rooms.  
     - **Applicable in**: R01, R06, R10, R13, R14, R16, R18.  
   - **Door Positions**: Use `resolve_door_positions` after tracing rooms.  
     - **Applicable in**: R03, R06, R12, R14, R16, R20.  
   - **Walls with Openings**: Use `cut_openings` after resolving doors.  
     - **Applicable in**: R06, R10, R14, R16.  

6. **Publish Only When Ready**: Submit via `publish` only after all required outputs (e.g., `floor_slabs`, `door_positions`, `walls_with_openings`) are confirmed in `available_outputs`.  
   - **Applicable in**: R01, R03, R06, R10, R12, R13, R14, R16, R18.  
   - **Counterexample**: R02 and R04 published prematurely, leading to rejections.  

**Unresolved Cases**:  
- **R05**: Failed to trace rooms after stitching, likely due to missing starting stock (e.g., `wall_axes`).  
- **R15**: Published without cutting openings, indicating incomplete workflow for `walls_with_openings`.  

**Key Insight**:  
The skill requires **sequential dependency checks** (e.g., `stitch_sheets` → `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `build_wall_footprints` → `trace_rooms`) and **conditional steps** based on deliverables. Always validate `available_outputs` before publishing to avoid rejections.