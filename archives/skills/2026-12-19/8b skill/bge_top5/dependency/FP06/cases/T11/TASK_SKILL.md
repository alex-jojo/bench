<trajectory_skill id="R02">


### Provisional Skill:  
**"To produce `floor_slabs`, the operation `trace_rooms` must be executed first to obtain `room_boundaries`."**  

---

### Observations & Applicability:  
1. **Established Path**:  
   - In trajectory `R02`, `trace_rooms` (step 5) generates `room_boundaries`, which is a required input for `build_floor_slabs` (step 6). The successful completion of `floor_slabs` depends on this sequence.  
   - The starting stock included `assembled_plan` and `metric_mosaic`, but `room_boundaries` was not present, necessitating `trace_rooms` to derive it.  

2. **Untested Possibility**:  
   - **Alternative**: Could `floor_slabs` be built without `room_boundaries` via another method (e.g., using `wall_network` or `wall_solids`)?  
   - **Evidence Rules Out**: This trajectory’s success relies explicitly on `room_boundaries` as a prerequisite for `build_floor_slabs`, and no other steps (e.g., `weld_endpoints`, `split_intersections`) directly enable slab creation.  

3. **Constraints**:  
   - **Single-Instance Limitation**: This rule applies to the context of `FP06` and the workflow in `R02`. Other instances may differ (e.g., if `room_boundaries` are precomputed or if slabs are derived from wall footprints).  
   - **Tool Dependency**: `build_floor_slabs` requires `room_boundaries` as per the tool’s design, per the provided `tools` definitions.  

---

### Resolved Cases:  
- **Confirmed**: `trace_rooms` → `room_boundaries` → `build_floor_slabs` is a valid sequence.  
- **Unresolved**: Whether `floor_slabs` can be generated without `room_boundaries` in alternative workflows (e.g., using `wall_solids` or `metric_mosaic` directly).  

This skill is actionable for future tasks in the same instance but must be applied cautiously, as it is derived from a single successful trajectory.
</trajectory_skill>

<trajectory_skill id="R03">


### Skill: **Mandatory Floor Slab Construction for Complete Model**  
**Supported Rule**: To satisfy the deliverable "complete_model," the `build_floor_slabs` tool must be executed **after** `extrude_walls` and **before** `publish`.  
**Applicability**: This rule applies when the target includes "room floors" (as in the work order title) and the starting_stock lacks `floor_slabs`.  

**Observations**:  
- The trajectory **R03** failed at `publish` despite completing wall-related steps (e.g., `wall_solids`, `walls_with_openings`).  
- The `floor_slabs` output was **never generated**, as `build_floor_slabs` was absent from the steps.  
- The required_output `complete_model` likely depends on both walls and floors, but the missing `floor_slabs` invalidated the deliverable.  

**Untested Possibility**:  
- Could `floor_slabs` be derived from other outputs (e.g., `source_sheets`)? The evidence rules this out, as `build_floor_slabs` is the only tool producing it.  

**Alternative Explanation**:  
- If the work order had omitted "room floors" from the target, `floor_slabs` might be unnecessary. However, the title explicitly includes "room floors," making this scenario unlikely.  

**Citation**: Trajectory `R03` (step 1–8) demonstrates the necessity of `build_floor_slabs` for a valid `complete_model`.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Floor Slab Construction Workflow  
**Supported Rules:**  
1. **Sequence Dependency:** To produce `floor_slabs`, the following steps must occur in order:  
   - `weld_endpoints` (to create `wall_network`)  
   - `build_wall_footprints` (to generate `wall_footprints`)  
   - `trace_rooms` (to identify `room_boundaries`)  
   - `build_floor_slabs` (to deliver `floor_slabs`).  
   **Applicability:** Valid in cases where `assembled_plan`, `metric_mosaic`, `source_sheets`, `split_axes`, and `wall_axes` are present in starting_stock.  

2. **Exclusion of Unnecessary Steps:** Tools like `calibrate_east_sheet`, `resolve_door_positions`, or `extrude_walls` are not required in this trajectory, suggesting they are irrelevant to the current deliverable.  

**Unresolved Cases:**  
- **Alternative Pathways:** The absence of `room_boundaries` in starting_stock implies `trace_rooms` is critical here, but other workflows might bypass it (e.g., using `wall_network` directly).  
- **Tool Redundancy:** `split_intersections` or `stitch_sheets` are not used, but their absence does not invalidate their potential role in other configurations.  

**Citations:**  
- Trajectory `R12` (steps 1–5) confirms the sequence produces `floor_slabs` without irreparable failures.  
- Observations in steps 1–4 validate intermediate outputs (`wall_network`, `wall_footprints`, `room_boundaries`) as prerequisites for `build_floor_slabs`.  

**Note:** This skill applies to the specific instance `FP06` and does not generalize to all scenarios.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: Floor Slab Construction Dependency

**Supported Rule:**  
To deliver floor slabs for enclosed rooms (`floor_slabs`), the `build_floor_slabs` tool must be executed **after** `extrude_walls` and `cut_openings` to ensure wall solids with openings are ready. This sequence is critical for aligning floor slab creation with structural wall preparation.

**Applicability:**  
This rule applies when the starting inventory includes `wall_footprints`, `split_axes`, and `assembled_plan` (as in `FP06`), and the target requires `floor_slabs`. The trajectory **R15** demonstrates that omitting `build_floor_slabs` leads to a publication rejection, confirming its necessity.

**Unresolved Cases:**  
- **Untested Possibility:** Could `build_floor_slabs` require additional inputs (e.g., room boundaries or calibration data) not explicitly listed in the starting stock?  
- **Evidence Rules Out:** The failure in `R15` confirms that `floor_slabs` cannot be generated without prior wall solids and openings, as these were present in the inventory at step 3.  

**Alternative Explanations:**  
- The `metric_mosaic` or `calibrate_*` tools might indirectly influence floor slab dimensions, but the trajectory does not test this.  
- The `trace_rooms` tool could define room boundaries, but its absence in `R15` does not invalidate the dependency on `build_floor_slabs` for the deliverable.  

**Citation:**  
Trajectory `R15` (step 4) rejects publication due to missing `floor_slabs`, confirming the necessity of `build_floor_slabs` after wall preparation.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: Completing a Floor-Plan Model  
**Supported Rules:**  
1. **Extrude walls first** to generate `wall_solids` (required for subsequent operations like `cut_openings`).  
   - Observations from trajectory R16 confirm that `extrude_walls` (step 1) produces `wall_solids`, which is a prerequisite for `cut_openings` (step 3).  
   - **Ruled out**: Skipping `extrude_walls` would leave no wall solids to cut openings into.  

2. **Resolve door positions** before cutting openings.  
   - `resolve_door_positions` (step 2) produces `door_positions`, which are used by `cut_openings` (step 3) to create `walls_with_openings`.  
   - **Ruled out**: Cutting openings without resolved door positions would result in unaligned openings.  

3. **Trace rooms** after walls with openings are created.  
   - `trace_rooms` (step 4) generates `room_boundaries`, which are needed for `build_floor_slabs` (step 5) to define floor slab extents.  
   - **Untested possibility**: Could `trace_rooms` be done earlier? The trajectory shows it is performed after `walls_with_openings`, but alternative workflows might exist if room boundaries are inferred from other data.  

4. **Build floor slabs** last to finalize the model.  
   - `build_floor_slabs` (step 5) produces `floor_slabs`, which, along with `walls_with_openings`, completes the `complete_model` deliverable.  
   - **Ruled out**: Building floor slabs before walls would risk misalignment with openings.  

**Unresolved Cases:**  
- The sequence of `split_intersections` or `weld_endpoints` (from starting_stock) is not explicitly tested in this trajectory. While these tools are in the inventory, their absence from the steps does not invalidate their potential use in alternative workflows.  
- The role of `calibrate_east_sheet`/`calibrate_west_sheet` (from starting_stock) is untested here, as the trajectory relies on `assembled_plan` and `metric_mosaic` directly.  

**Applicability:** This skill applies to instances where the starting_stock includes `assembled_plan`, `metric_mosaic`, `wall_footprints`, and `wall_network`, and the target deliverable requires walls with openings and floor slabs.  
**Caveat:** The trajectory does not test all permutations (e.g., reordering `trace_rooms` or omitting `split_intersections`), so alternative paths may exist.
</trajectory_skill>