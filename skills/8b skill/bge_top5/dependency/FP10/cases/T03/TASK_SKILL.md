<trajectory_skill id="R03">


### Skill: Floor Slab Construction Sequence  
**Applicability**: When starting with `assembled_plan`, `metric_mosaic`, `source_sheets`, and `wall_axes`, the sequence `split_intersections → weld_endpoints → trace_rooms → build_floor_slabs` is required to produce `floor_slabs` for publication.  
**Observations**:  
- Trajectory R03 confirms this sequence works:  
  - `split_intersections` (step 1) and `weld_endpoints` (step 2) create `split_axes` and `wall_network`, enabling `trace_rooms` (step 3) to generate `room_boundaries`.  
  - `build_floor_slabs` (step 4) directly produces the required output `floor_slabs`, which is then published (step 5).  
- **Untested Possibility**: Alternative paths (e.g., skipping `split_intersections` or `trace_rooms`) might exist but are not validated here.  
- **Ruled Out**: Missing steps like `split_intersections` or `trace_rooms` would prevent `floor_slabs` generation, as shown by the trajectory’s dependency chain.  
**Note**: This sequence is confirmed for the given context but does not establish a universal rule. Other workflows may vary based on starting stock or deliverable requirements.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Floor-Plan Completion Sequence  
**Supported Rules:**  
1. **Door Position Resolution → Room Tracing → Floor Slabs → Wall Footprints → Wall Extrusion → Openings Cut → Publication**  
   - Resolving door positions (`resolve_door_positions`) and tracing rooms (`trace_rooms`) must precede building floor slabs (`build_floor_slabs`) and wall footprints (`build_wall_footprints`).  
   - Extruding walls (`extrude_walls`) requires wall footprints and room boundaries.  
   - Cutting openings (`cut_openings`) depends on wall solids and door positions.  
   - Publication (`publish`) requires all prior steps to complete the `complete_model`.  

**Applicability:**  
Valid for trajectories where starting_stock includes `assembled_plan`, `metric_mosaic`, `split_axes`, `wall_axes`, and `wall_network`.  

**Unresolved Cases:**  
- Alternative sequences (e.g., extruding walls before resolving door positions) may exist but are not tested here.  
- The dependency between `stitch_sheets`/`calibrate_east_west` and other steps is unexplored in this instance.  

**Observations:**  
- Trajectory R10 confirms this sequence works for the target deliverable.  
- No irreversible failures occurred, and publication was accepted.  

**Caveats:**  
- This rule is provisional; other workflows might succeed under different conditions.  
- Missing inputs (e.g., `source_sheets`) do not invalidate the sequence but may affect broader tasks.  

**Cited Evidence:**  
- Trajectory R10 (steps 1–7) demonstrates the sequence’s validity.  
- All outputs are available for publication, aligning with the required `complete_model`.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill:  
**"To deliver floor slabs, first weld wall endpoints into a network, then trace room boundaries, and finally build the floor slabs."**  

#### **Supported Rules and Applicability**  
1. **Weld Endpoints → Wall Network**:  
   - The trajectory shows `weld_endpoints` (producing `wall_network`) is a prerequisite for `trace_rooms` (producing `room_boundaries`). This step is necessary to form a coherent wall structure for room identification.  
   - **Observation**: Step 1 (`weld_endpoints`) was executed and validated, contributing to the process score.  

2. **Trace Rooms → Room Boundaries**:  
   - `trace_rooms` (producing `room_boundaries`) depends on the `assembled_plan` and `wall_network` (from Step 1). This step identifies enclosed rooms, which is critical for `build_floor_slabs`.  
   - **Observation**: Step 2 (`trace_rooms`) was executed, confirming room boundaries as a required intermediate output.  

3. **Build Floor Slabs → Final Output**:  
   - `build_floor_slabs` (producing `floor_slabs`) requires `room_boundaries` (from Step 2) and is the direct deliverable.  
   - **Observation**: Step 3 (`build_floor_slabs`) was executed, achieving the required output.  

4. **Publication**:  
   - `publish` is triggered only after all required outputs (`floor_slabs`) are confirmed.  
   - **Observation**: Step 4 (`publish`) was accepted, validating the sequence.  

#### **Unresolved Cases**  
- **Alternative Paths**:  
  - Could `trace_rooms` bypass `weld_endpoints`? The evidence rules this out, as `wall_network` (from `weld_endpoints`) is explicitly listed in the starting stock and used in Step 2.  
  - Could `build_floor_slabs` use `wall_solids` or `wall_footprints` instead of `room_boundaries`? The trajectory does not include these steps, and the starting stock lacks them, so this remains untested.  

#### **Citations**  
- **Trajectory R11**: Steps 1–4 confirm the sequence and successful publication (`task_success`: true).  
- **Observations**: Each step’s `process_score` increment aligns with the completion of required operations.  

This skill applies to instances with similar starting stocks (e.g., `assembled_plan`, `wall_axes`, `split_axes`) and target outputs (`floor_slabs`). Alternative dependencies (e.g., `wall_solids`) may exist but are not validated here.
</trajectory_skill>

<trajectory_skill id="R15">


### Skill: Floor Slab Construction Dependency  
**Supported Rule**: To deliver floor slabs, **trace_rooms** must be executed first to generate **room_boundaries**, which are prerequisites for **build_floor_slabs**.  
**Applicability**: Valid when the required output is **floor_slabs** and the starting inventory includes **assembled_plan**, **door_positions**, **metric_mosaic**, **split_axes**, **wall_axes**, **wall_network**, or **source_sheets**.  
**Unresolved Case**: The trajectory failed because **build_floor_slabs** was omitted, proving that its absence invalidates the deliverable. However, the necessity of intermediate wall operations (e.g., **extrude_walls**) remains untested in this context.  
**Observations**:  
- Trajectory R15’s failure (publication_rejected) confirms that **floor_slabs** was missing, despite completing **trace_rooms** (step 1).  
- **build_floor_slabs** was never called, even though **room_boundaries** (produced by **trace_rooms**) was available.  
**Alternative Explanation**: The workflow might require wall solids or footprints to align floor slabs with structural elements, but this was not tested in the provided instance.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: Floor-Plan Completion Sequence  
**Supported Rule:** To deliver a complete floor-plan model, perform operations in the following order:  
1. **Build floor slabs** (`build_floor_slabs`) to generate `floor_slabs`.  
2. **Build wall footprints** (`build_wall_footprints`) to produce `wall_footprints`.  
3. **Extrude walls** (`extrude_walls`) to create `wall_solids` from footprints.  
4. **Cut openings** (`cut_openings`) using `door_positions` to form `walls_with_openings`.  
5. **Publish** (`publish`) only after all artifacts (`assembled_plan`, `metric_mosaic`, `room_boundaries`, `walls_with_openings`, `floor_slabs`) are confirmed.  

**Applicability:** This sequence works when starting_stock includes `assembled_plan`, `door_positions`, `metric_mosaic`, `room_boundaries`, `source_sheets`, `split_axes`, `wall_axes`, and `wall_network`.  

**Unresolved Cases:**  
- **Alternative Order:** If `extrude_walls` is skipped, `wall_solids` (required for `cut_openings`) would be missing, invalidating the model.  
- **Untested Possibility:** Could `cut_openings` be performed before `extrude_walls`? The evidence rules this out, as `wall_solids` is a prerequisite for openings.  

**Observation Cite:** Trajectory R20 (FP10) shows all steps succeed in sequence, with `publish` accepted as the final action. This does not establish an "always" rule but confirms the sequence works in this context.
</trajectory_skill>