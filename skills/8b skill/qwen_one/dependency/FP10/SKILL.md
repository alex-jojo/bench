

### Reusable Skill: Floor-Plan Construction Workflow

**Supported Rules:**
1. **Door Position Resolution**  
   - **Applicability:** Required output is `door_positions`.  
   - **Sequence:**  
     - `split_intersections` → `weld_endpoints` → `resolve_door_positions`.  
   - **Unresolved Cases:** If `wall_axes` or `split_axes` are missing, `resolve_door_positions` may fail.  

2. **Floor Slab Generation**  
   - **Applicability:** Required output is `floor_slabs`.  
   - **Sequence:**  
     - `trace_rooms` → `build_floor_slabs`.  
   - **Unresolved Cases:** If `room_boundaries` are missing, `build_floor_slabs` may fail.  

3. **Wall Model with Openings**  
   - **Applicability:** Required output is `walls_with_openings`.  
   - **Sequence:**  
     - `build_wall_footprints` → `extrude_walls` → `cut_openings`.  
   - **Unresolved Cases:** If `wall_solids` are missing, `cut_openings` may fail.  

4. **General Preprocessing**  
   - **Applicability:** For tasks requiring `assembled_plan` or `metric_mosaic`.  
   - **Sequence:**  
     - `split_intersections` → `weld_endpoints` → `trace_rooms` (if rooms are needed).  
   - **Unresolved Cases:** If `assembled_plan` is missing, `stitch_sheets` or `calibrate_mosaic` may be required first.  

**Counterexamples:**  
- **R02 (Wall Model Failure):** Missed `build_wall_footprints` or `extrude_walls`, leading to rejected publication.  
- **R06 (Floor Slab Failure):** Skipped `trace_rooms`, causing incomplete inventory for `build_floor_slabs`.  
- **R08 (Wall Model Failure):** `build_wall_footprints` failed due to missing `assembled_plan` or `metric_mosaic`.  

**Resolutions:**  
- Ensure all prerequisites (e.g., `wall_axes`, `room_boundaries`, `wall_solids`) are present before critical steps.  
- Validate inventory via `inspect` before publishing to avoid irreversible failures.  
- Reorder steps if starting stock varies (e.g., use `stitch_sheets`/`calibrate_mosaic` for fragmented inputs).  

**Unresolved Alternatives:**  
- For `complete_model`, the sequence `build_floor_slabs` → `build_wall_footprints` → `extrude_walls` → `cut_openings` is optimal, but some trajectories (e.g., R04) failed due to missing intermediate outputs.  
- `trace_rooms` may be optional for certain tasks, but its absence risks incomplete floor slabs or wall footprints.  

This skill balances efficiency with robustness, prioritizing critical steps while accounting for variations in starting stock and task requirements.