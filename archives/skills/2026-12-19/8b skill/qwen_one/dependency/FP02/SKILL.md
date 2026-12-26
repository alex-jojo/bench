

### Reusable Skill: Wall-Structure Preparation and Door Positioning Workflow

**Supported Rules:**
1. **Wall Network Formation**  
   - **Applicability:** Required for all tasks involving walls (e.g., `walls_with_openings`, `floor_slabs`).  
   - **Steps:**  
     - `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `build_wall_footprints` (if needed) → `extrude_walls` (if needed).  
   - **Rationale:** These steps create a coherent wall network (`wall_network`) by aligning axes, splitting at intersections, and joining endpoints. This is foundational for subsequent operations like door positioning and extrusion.  
   - **Counterexamples:** Trajectories like **R03** failed to build `floor_slabs` without first tracing rooms, highlighting the need for room boundaries (`room_boundaries`) as a prerequisite.

2. **Door Position Resolution**  
   - **Applicability:** Required for tasks needing door coordinates (e.g., `door_positions`, `walls_with_openings`).  
   - **Steps:**  
     - `resolve_door_positions` (after wall network formation).  
   - **Rationale:** Door positions depend on accurate wall geometry. This step maps openings to model coordinates, enabling precise cuts.  
   - **Counterexamples:** **R07** failed to publish `door_positions` without first building wall footprints, showing missing dependencies.

3. **Room Boundary Tracing**  
   - **Applicability:** Required for floor slab generation (`floor_slabs`).  
   - **Steps:**  
     - `trace_rooms` (after wall network formation).  
   - **Rationale:** Identifies enclosed areas to define floor slab boundaries.  
   - **Counterexamples:** **R02** failed to publish `floor_slabs` without tracing rooms, emphasizing the necessity of this step.

4. **Final Assembly and Publication**  
   - **Applicability:** Required for all deliverables.  
   - **Steps:**  
     - Ensure all intermediate outputs (e.g., `wall_network`, `door_positions`, `room_boundaries`) are present before `publish`.  
   - **Rationale:** Publication fails if prerequisites are missing (e.g., **R04** rejected due to incomplete outputs).  
   - **Unresolved Cases:** Trajectories like **R15** failed during publication despite completing steps, suggesting potential tool-specific constraints or resource limits.

**Unresolved Alternatives:**  
- **Order of Wall Extrusion vs. Door Cutting:** Some workflows (e.g., **R06**) extrude walls before cutting openings, while others (e.g., **R18**) cut openings first. This ambiguity requires context-specific rules.  
- **Dependency on Room Boundaries:** Tasks like **R05** succeed without explicit room tracing, implying alternate pathways for floor slab generation.  

**Skill Summary:**  
This skill combines wall preparation (`extract_wall_axes`, `split_intersections`, `weld_endpoints`), door positioning, and room tracing to generate required outputs. It ensures dependencies are met before publication, with flexibility for task-specific variations. Trajectories failing due to missing steps (e.g., **R02**, **R07**) underscore the importance of strict adherence to this workflow.