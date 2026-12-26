---
name: dependency-fp04-r03
description: |
  Skill: Sequential Processing for Floor Slabs
---

### Skill: Sequential Processing for Floor Slabs  
**Supported Rules**:  
1. **Dependent Operations**: To produce `floor_slabs`, the following steps must be executed in sequence:  
   - `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `trace_rooms` → `build_floor_slabs`.  
   This chain establishes wall axes, resolves intersections, forms a wall network, identifies rooms, and finally constructs floor slabs.  
2. **Starting Stock Utilization**: The initial outputs `assembled_plan`, `metric_mosaic`, and `source_sheets` are prerequisites for calibrating and tracing rooms.  
3. **Publication Requirement**: `publish` must be called **only after** `floor_slabs` is generated, as confirmed by the terminal `publication_accepted` outcome.  

**Applicability**:  
Valid for work orders requiring `floor_slabs` as the deliverable, provided the starting stock includes `assembled_plan`, `metric_mosaic`, and `source_sheets`.  

**Unresolved Cases**:  
- **Alternative Paths**: The trajectory does not test whether `trace_rooms` is strictly necessary (e.g., could `build_floor_slabs` bypass room boundaries?).  
- **Tool Redundancy**: The absence of `calibrate_east_sheet`/`calibrate_west_sheet` in this workflow suggests they are irrelevant for floor slab generation, but this requires further validation.  

**Citations**:  
- Trajectory `R03` demonstrates the sequence leading to a successful `floor_slabs` delivery.  
- Observations confirm each step adds critical outputs (e.g., `wall_network`, `room_boundaries`) required for subsequent operations.  
- The `process_score` increments linearly with each step, reinforcing dependency order.
