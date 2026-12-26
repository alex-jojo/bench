

**Skill: Sequential Processing for Floor-Plan Deliverables**  
**Applicable Rules:**  
1. **Extract Wall Axes**: Always first to establish spatial relationships.  
2. **Split Intersections**: Required to refine axes at crossings.  
3. **Weld Endpoints**: Joins wall networks for consistency.  
4. **Build Wall Footprints**: Mandatory for floor slab and wall models.  
5. **Trace Rooms**: Essential for floor slabs and room-boundary tasks.  
6. **Resolve Door Positions**: Critical for door-specific deliverables.  
7. **Cut Openings**: Required for walls_with_openings.  
8. **Calibrate Mosaic**: Only if `metric_mosaic` is not in starting stock.  

**Applicability:**  
- **Door Positions**: After `split_intersections` and `weld_endpoints`, use `resolve_door_positions` and publish.  
- **Floor Slabs**: After `trace_rooms`, use `build_floor_slabs` and publish.  
- **Walls with Openings**: After `resolve_door_positions`, use `cut_openings` and publish.  
- **Complete Model**: Combine `build_floor_slabs`, `walls_with_openings`, and `room_boundaries` before publishing.  

**Unresolved Cases:**  
- **R03**: Failed to trace rooms, missing `room_boundaries`.  
- **R06**: Missed `extrude_walls` for `wall_solids`, leading to rejection.  
- **R08**: `trace_rooms` failed due to missing `wall_axes`.  

**Key Insight:**  
Always validate starting stock for required outputs (e.g., `metric_mosaic` or `wall_axes`). If missing, perform calibrations or extrusions first. Reuse existing outputs to minimize steps, but ensure all dependencies (e.g., `wall_network` for `cut_openings`) are present before publishing.