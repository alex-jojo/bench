

### Reusable Skill: Floor-Plan Construction Workflow

**Supported Rules:**
1. **Door Position Resolution**  
   - **Applicability:** Required when target is `door_positions`.  
   - **Sequence:**  
     - `split_intersections` → `weld_endpoints` → `resolve_door_positions`.  
   - **Rationale:** Splitting and welding axes ensures wall network coherence, enabling accurate door position mapping.  
   - **Counterexamples:** Trajectory R05 bypassed `split_intersections` if `wall_axes` were already present in starting stock.  

2. **Floor Slab Generation**  
   - **Applicability:** Required when target is `floor_slabs`.  
   - **Sequence:**  
     - `trace_rooms` → `build_floor_slabs`.  
   - **Rationale:** Room boundaries (`room_boundaries`) are prerequisites for slab creation.  
   - **Counterexamples:** Trajectory R01 skipped `trace_rooms` but succeeded due to pre-existing `room_boundaries` in starting stock.  

3. **Wall Model with Openings**  
   - **Applicability:** Required when target is `walls_with_openings`.  
   - **Sequence:**  
     - `build_wall_footprints` → `extrude_walls` → `cut_openings`.  
   - **Rationale:** Footprints and extrusion form walls, while openings are cut using door positions.  
   - **Counterexamples:** Trajectory R02 failed due to missing `cut_openings` step, despite having `wall_solids`.  

**Unresolved Cases:**  
- **Conditional Dependencies:**  
  - `split_intersections` and `weld_endpoints` may be skipped if `wall_axes`/`wall_network` are already present (e.g., R05).  
  - `trace_rooms` is optional if `room_boundaries` are in starting stock (e.g., R01).  
- **Order Variability:**  
  - Some trajectories (e.g., R10) integrate `build_floor_slabs` and `build_wall_footprints` in parallel, while others (e.g., R03) prioritize one over the other.  

**Key Observations:**  
- **Common Preprocessing:** `split_intersections` and `weld_endpoints` are critical for wall network preparation across most tasks.  
- **Final Steps:** All successful workflows require `publish` after completing the target output.  
- **Failure Patterns:** Missing steps like `cut_openings` (R02) or `trace_rooms` (R06) directly correlate with publication rejections.  

**Applicability:**  
This skill is reusable for tasks requiring `door_positions`, `floor_slabs`, or `walls_with_openings`, with adjustments based on starting stock. Unresolved cases involve conditional step omission when prerequisites are already met.