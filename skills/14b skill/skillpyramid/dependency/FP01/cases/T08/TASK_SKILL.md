# Room Floor Slab Delivery Workflow  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Generate floor slabs for every enclosed room in a construction plan using calibrated fragments and structural wall data.  

## Possible Strategies  
1. Assemble drawing fragments into a unified plan.  
2. Process wall geometry to form a coherent network.  
3. Identify room boundaries from the wall network.  
4. Fabricate floor slabs for each room.  
5. Verify deliverable completeness before submission.  

## Retrieved Lessons  
- **floor-plan-assembly-publication-workflow**: Confirms that assembling fragments (`stitch_sheets`) and processing wall networks (`extract_wall_axes` → `split_intersections` → `weld_endpoints`) are prerequisites for room boundary detection.  
- **dependency-fp01-r20**: Establishes that `weld_endpoints` → `trace_rooms` → `build_floor_slabs` is a required sequence for room-specific slab generation.  
- **dependency-fp01-r03**: Highlights that `floor_slabs` must be explicitly generated and confirmed in inventory before submission.  

## Execution Checklist  
1. **Assemble Drawing Fragments**  
   - Use `stitch_sheets` to combine `source_sheets` into `assembled_plan` (if not already present in starting_stock).  

2. **Extract and Process Wall Geometry**  
   - Run `extract_wall_axes` to generate `wall_axes`.  
   - Execute `split_intersections` to produce `split_axes`.  
   - Apply `weld_endpoints` to join coincident endpoints into a `wall_network`.  

3. **Identify Room Boundaries**  
   - Use `trace_rooms` on the `wall_network` to derive `room_boundaries`.  

4. **Fabricate Floor Slabs**  
   - Execute `build_floor_slabs` using `room_boundaries` to generate `floor_slabs`.  

5. **Verify Deliverable Completeness**  
   - Confirm `floor_slabs` is in inventory.  
   - Use `inspect` to validate no unexecuted dependencies or voided steps.  

6. **Submit Final Deliverable**  
   - Call `publish` only when `floor_slabs` is confirmed in inventory.  

## Cautions  
- Avoid recalibrating already processed fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) unless `assembled_plan` is unverified.  
- Ensure `wall_network` is fully constructed before tracing rooms.  
- Monitor work units (12 available) and calls (14 remaining) to prevent exhaustion.  
- Do not assume `floor_slabs` is pre-generated; explicitly execute `build_floor_slabs` if not in starting_stock.  

Current observations and environment feedback always override this skill.