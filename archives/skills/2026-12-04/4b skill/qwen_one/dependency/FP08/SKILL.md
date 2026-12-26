

**Skill: Sequential Processing for Floor-Plan Deliverables**  
**Rules:**  
1. **Calibrate Mosaic First**: Always start with `calibrate_mosaic` to align fragments (observed in R01, R02, R05).  
2. **Extract Axes and Split Intersections**: Follow with `extract_wall_axes` and `split_intersections` to define wall networks (R01, R05).  
3. **Weld Endpoints and Build Footprints**: Use `weld_endpoints` and `build_wall_footprints` to establish wall connections (R01, R02).  
4. **Trace Rooms**: Use `trace_rooms` to identify room boundaries (R01, R02, R05).  
5. **Resolve Door Positions Before Cutting Openings**: If `walls_with_openings` is required, resolve door positions (`resolve_door_positions`) **before** `cut_openings` (R05, R19 vs. R03).  
6. **Build Floor Slabs if Required**: For `floor_slabs`, use `build_floor_slabs` after tracing rooms (R02, R12).  
7. **Publish Only After All Dependencies**: Submit via `publish` only when all required outputs (e.g., `door_positions`, `walls_with_openings`, `floor_slabs`) are in the inventory.  

**Unresolved Cases**:  
- **R06**: Failed to trace rooms (`trace_rooms`) after stitching sheets, leading to rejection.  
- **R11**: `resolve_door_positions` failed despite prior steps, suggesting missing dependencies.  
- **R17**: `publish` rejected without `walls_with_openings`, indicating incomplete processing.  

**Counterexamples**:  
- **R03**: Cut openings (`cut_openings`) before resolving door positions, causing failure.  
- **R04**: Missed `resolve_door_positions`, leading to invalid `walls_with_openings`.  

**Applicability**:  
- **Success Cases (R01, R02, R05, R10, R12, R13, R14, R16, R19, R20)**: Followed the sequential rules with no skipped steps.  
- **Failure Cases (R03, R04, R06, R07, R08, R09, R11, R15, R17, R18)**: Violated the order of resolving door positions before cutting openings or missed critical steps like `trace_rooms`.  

**Preserved Alternatives**:  
- Some trajectories (e.g., R05) omitted `build_floor_slabs` when `walls_with_openings` was the target, showing flexibility in step selection based on output requirements.