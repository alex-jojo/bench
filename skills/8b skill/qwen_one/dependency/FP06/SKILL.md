

### Reusable Skill: **"Floor-Plan Construction Workflow"**

**Supported Rules:**  
1. **Sequential Processing Chain:**  
   - **Extract Wall Axes** → **Split Intersections** → **Weld Endpoints** → **Build Wall Footprints** → **Extrude Walls** → **Resolve Door Positions** → **Cut Openings** → **Trace Rooms** → **Build Floor Slabs** → **Publish**.  
   - *Applicability:* Required for tasks involving walls, doors, and room floors (e.g., `walls_with_openings`, `floor_slabs`, `complete_model`).  
   - *Counterexample:* Trajectories like **R03** failed due to missing `walls_with_openings` before publication, highlighting the need for strict step ordering.  

2. **Conditional Step Inclusion:**  
   - **Door Position Resolution** is mandatory for `door_positions` or `walls_with_openings` tasks.  
   - **Trace Rooms** is required for `floor_slabs` but optional for pure wall models.  
   - *Counterexample:* **R04** failed because it skipped `trace_rooms` and `build_floor_slabs`, leading to incomplete outputs.  

3. **Dependency Validation:**  
   - Ensure `assembled_plan` and `metric_mosaic` are present in starting stock (common in all successful trajectories).  
   - If `wall_solids` or `walls_with_openings` are missing, prioritize `extrude_walls` or `cut_openings` before publishing.  
   - *Counterexample:* **R06** failed due to missing `wall_solids` before `cut_openings`, violating dependency rules.  

4. **Early Termination Check:**  
   - Use `inspect` to verify available outputs before critical steps (e.g., `cut_openings` requires `wall_solids`).  
   - *Counterexample:* **R08** failed due to an irreversible failure during `trace_rooms`, likely from incomplete wall data.  

**Unresolved Cases:**  
- **Variability in Starting Stock:** Trajectories like **R08** lack `wall_axes` initially, requiring additional steps (e.g., `stitch_sheets`, `calibrate_mosaic`) before proceeding.  
- **Ambiguity in Target Output:** For `complete_model`, the order of `build_floor_slabs` vs. `cut_openings` may vary, but success requires both.  

**Skill Summary:**  
This workflow ensures all intermediate artifacts (walls, doors, rooms) are constructed in sequence, validated for dependencies, and finalized with publication. Adjust steps based on target output and starting stock, but prioritize the core chain: axes → walls → openings → floors. Use `inspect` to catch missing dependencies early.