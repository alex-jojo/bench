

**Skill: Sequential Processing for Floor-Plan Deliverables**  
**Applicable Rules:**  
1. **Calibrate Mosaic First**: Begin with `calibrate_mosaic` to ensure metric alignment, unless starting stock already includes `metric_mosaic`.  
2. **Extract Wall Axes**: Use `extract_wall_axes` to define structural boundaries.  
3. **Split Intersections**: Apply `split_intersections` to refine axes at crossings.  
4. **Weld Endpoints**: Join coincident endpoints via `weld_endpoints` to form a cohesive wall network.  
5. **Trace Rooms**: Use `trace_rooms` to identify room boundaries.  
6. **Conditional Steps**:  
   - For **door positions** (`door_positions`): Use `resolve_door_positions` after tracing rooms.  
   - For **walls with openings** (`walls_with_openings`): After resolving door positions, apply `cut_openings`.  
   - For **floor slabs** (`floor_slabs`): After tracing rooms, use `build_floor_slabs`.  
   - For **complete models**: Combine all steps (walls, floors, doors) and finalize with `cut_openings`.  
7. **Publish Only When Ready**: Submit via `publish` only when the required output is in `available_outputs`.  

**Unresolved Cases:**  
- **R08**: `resolve_door_positions` failed due to missing inputs, but no counterexample exists for this step.  
- **R13**: Failed to publish after resolving doors, but no clear reason in logs (may require additional checks).  

**Key Insight**: The order of processing (calibration → axes → intersections → rooms) is critical. Conditional steps depend on the target output, and publishing must wait until all required artifacts are confirmed.