

### Reusable Skill for Floor-Plan Processing

**Supported Rules and Applicability:**

1. **Core Workflow for Door Positions (R01, R05, R10):**
   - **Sequence:**  
     `extract_wall_axes → split_intersections → weld_endpoints → build_wall_footprints → trace_rooms → resolve_door_positions → publish`  
   - **Applicability:** Required when the target is `door_positions`.  
   - **Counterexamples:** Trajectory R07 failed due to missing `extrude_walls` before resolving door positions, leading to invalid coordinates.  

2. **Core Workflow for Floor Slabs (R02, R12, R16):**  
   - **Sequence:**  
     `split_intersections → weld_endpoints → build_wall_footprints → trace_rooms → build_floor_slabs → publish`  
   - **Applicability:** Required when the target is `floor_slabs`.  
   - **Counterexamples:** Trajectory R08 failed because `build_floor_slabs` was published prematurely without completing `trace_rooms`.  

3. **Core Workflow for Walls with Openings (R03, R05, R10, R14, R19):**  
   - **Sequence:**  
     `split_intersections → weld_endpoints → build_wall_footprints → extrude_walls → trace_rooms → resolve_door_positions → cut_openings → publish`  
   - **Applicability:** Required when the target is `walls_with_openings`.  
   - **Counterexamples:** Trajectory R03 failed due to missing `extrude_walls` before `cut_openings`, resulting in incomplete wall solids.  

4. **Unresolved Cases:**  
   - **Starting Stock Variations:** Trajectories with minimal starting stock (e.g., R05, R06) required additional steps like `stitch_sheets` or `calibrate_mosaic` to unlock subsequent operations.  
   - **Order Flexibility:** Some workflows (e.g., R01) skipped `extrude_walls` for door positions, but this was valid only when walls were already solid.  

**Key Observations:**  
- **Dependency Chains:** Most workflows rely on a chain of geometric preprocessing (`extract_wall_axes → split_intersections → weld_endpoints → build_wall_footprints → trace_rooms`).  
- **Critical Steps:** `resolve_door_positions` and `cut_openings` are only valid after fully defining walls and rooms.  
- **Submission Condition:** `publish` requires all target outputs (e.g., `walls_with_openings`, `floor_slabs`, `door_positions`) to be in the inventory.  

**Unresolved Alternatives:**  
- Trajectories like R06 and R07 failed due to missing intermediate steps (e.g., `trace_rooms`), but the root cause was incomplete preprocessing rather than the sequence itself.  
- Some workflows (e.g., R04) attempted to publish prematurely, highlighting the need to verify all required outputs before submission.  

This skill ensures minimal calls by reusing validated sequences while avoiding irreversible errors from missing dependencies.