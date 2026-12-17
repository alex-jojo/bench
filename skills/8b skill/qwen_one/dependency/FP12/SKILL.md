

### Reusable Skill: Floor-Plan Processing Pipeline

**Supported Rules:**  
1. **Core Sequence for Wall/Room Processing**  
   - Always execute: `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `trace_rooms`  
   - These steps create a coherent wall network and room boundaries, enabling downstream operations like floor slabs or door positioning.  

2. **Target-Specific Branching**  
   - **Door Positions**: After `trace_rooms`, use `resolve_door_positions` → `publish`.  
   - **Floor Slabs**: After `trace_rooms`, use `build_floor_slabs` → `publish`.  
   - **Walls with Openings**: After `trace_rooms`, use `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` → `publish`.  

3. **Preprocessing Requirements**  
   - If `assembled_plan` is missing, first use `stitch_sheets` → `calibrate_mosaic` to assemble and calibrate the plan.  
   - If `wall_footprints` are missing, use `build_wall_footprints` before extruding walls.  

**Unresolved Cases:**  
- **Missing Initial Artifacts**: Trajectories like R06 failed due to missing `wall_footprints` in starting stock, requiring additional steps (`stitch_sheets`, `calibrate_mosaic`).  
- **Order of Operations**: R02 failed because `cut_openings` was omitted, while R05 succeeded by including it. This highlights the necessity of `cut_openings` for walls_with_openings.  

**Applicability:**  
This pipeline works for all targets (door positions, floor slabs, walls_with_openings) when the starting stock includes `assembled_plan` or can be assembled via `stitch_sheets`. Always validate intermediate outputs (e.g., `wall_network`, `room_boundaries`) before branching.  

**Counterexamples:**  
- R07 failed to publish door positions because `trace_rooms` was skipped, bypassing room boundary detection.  
- R11 failed due to missing `resolve_door_positions` in the workflow, showing dependency on prior steps.  

**Key Insight:**  
The pipeline prioritizes structural coherence (`wall_network`, `room_boundaries`) as prerequisites for all deliverables, ensuring robustness across varying starting conditions.