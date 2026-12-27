

### Skill Output

**Skill Name:** Sequential Processing for Floor-Plan Deliverables  
**Description:** A reusable skill to infer and execute the correct sequence of processing steps based on the target deliverable, leveraging available outputs and tools to minimize calls while ensuring successful publication.

---

**Supported Rules:**  
1. **Door Positions (door_positions):**  
   - **Sequence:** `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `trace_rooms` → `resolve_door_positions` → `publish`.  
   - **Applicability:** Required when the target is `door_positions`.  
   - **Counterexample:** In **R07**, `trace_rooms` was skipped, leading to a failed publication.  

2. **Walls with Openings (walls_with_openings):**  
   - **Sequence:** `split_intersections` → `weld_endpoints` → `trace_rooms` → `extrude_walls` → `resolve_door_positions` → `cut_openings` → `publish`.  
   - **Applicability:** Required when the target is `walls_with_openings`.  
   - **Counterexample:** In **R02**, `build_wall_footprints` was executed unnecessarily, causing a failed publication.  

3. **Floor Slabs (floor_slabs):**  
   - **Sequence:** `trace_rooms` → `build_floor_slabs` → `publish`.  
   - **Applicability:** Required when the target is `floor_slabs`.  
   - **Counterexample:** In **R08**, `build_wall_footprints` was executed, but `floor_slabs` was not generated, leading to failure.  

4. **Complete Model (complete_model):**  
   - **Sequence:** `extrude_walls` → `resolve_door_positions` → `cut_openings` → `publish`.  
   - **Applicability:** Required when the target is `complete_model`.  
   - **Counterexample:** In **R14**, `build_wall_footprints` and `build_floor_slabs` were executed, but `complete_model` was not generated, leading to failure.  

---

**Unresolved Cases:**  
- **R06:** `build_wall_footprints` failed due to missing inputs (e.g., `wall_network` not available in starting stock).  
- **R17:** `publish` failed despite completing all steps, suggesting a dependency on `walls_with_openings` not being generated.  

---

**Key Observations:**  
- **Order Matters:** Steps like `split_intersections` and `weld_endpoints` are prerequisites for subsequent tools (e.g., `trace_rooms`, `extrude_walls`).  
- **Avoid Redundancy:** Tools like `build_wall_footprints` are only needed if the target requires wall footprints (e.g., `walls_with_openings`).  
- **Publication Check:** Always verify that the required output is in `available_outputs` before calling `publish`.  

**Trajectory IDs:**  
- **R01, R03, R05, R10, R12, R13, R18, R19, R20:** Succeeded by following the correct sequence.  
- **R02, R04, R07, R08, R09, R11, R14, R16, R17:** Failed due to missing steps, redundant operations, or incorrect order.  

This skill ensures minimal calls by aligning tool execution with the target deliverable and available inputs.