<trajectory_skill id="R01">


### Provisional Skill: Floor Slab Construction Dependency Chain

**Supported Rule**:  
To produce `floor_slabs`, the following steps must be executed in sequence:  
1. **Stitch sheets** (`stitch_sheets`) to create `assembled_plan`.  
2. **Extract wall axes** (`extract_wall_axes`) from the plan.  
3. **Split intersections** (`split_intersections`) to refine axes.  
4. **Weld endpoints** (`weld_endpoints`) to form a wall network.  
5. **Build wall footprints** (`build_wall_footprints`) based on the network.  
6. **Trace rooms** (`trace_rooms`) to identify room boundaries.  
7. **Build floor slabs** (`build_floor_slabs`) using the room boundaries.  

**Applicability**:  
This chain is required when starting stock lacks `wall_footprints`, `room_boundaries`, or `floor_slabs`. The sequence ensures dependencies are met for room boundary detection and slab generation.  

**Unresolved Cases**:  
- If `wall_footprints` or `room_boundaries` are already present, steps 5–6 may be skipped.  
- Alternative workflows might bypass `stitch_sheets` if the `assembled_plan` is pre-existing.  

**Evidence**:  
Trajectory R01 confirms this chain was successful. Missing any step (e.g., omitting `trace_rooms`) would void the `floor_slabs` output, as observed in the `candidate_voided` status of failed attempts.  

**Caveat**:  
This sequence is context-specific to the starting stock (`east_metric`, `west_metric`, `source_sheets`). Other instances with different initial artifacts may require adjustments.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Building Floor Slabs Requires Room Boundaries and Wall Footprints

**Supported Rules:**  
1. **Sequence Dependency:** To produce `floor_slabs`, the operations `trace_rooms` (to generate `room_boundaries`) and `build_wall_footprints` (to generate `wall_footprints`) must precede `build_floor_slabs`.  
2. **Intermediate Outputs:** The `floor_slabs` output is only valid if `room_boundaries` and `wall_footprints` are present in the inventory.  
3. **Final Publication:** Once `floor_slabs` is generated, the `publish` tool can be used to finalize the work order, as confirmed by the terminal `publication_accepted` status in trajectory R13.  

**Applicability:**  
This sequence applies to work orders requiring `floor_slabs` as the deliverable, provided the starting inventory includes `assembled_plan`, `split_axes`, `wall_axes`, and calibration outputs (`east_metric`, `west_metric`).  

**Unresolved Cases:**  
- **Alternative Paths:** The trajectory does not test whether `build_floor_slabs` could be achieved without `trace_rooms` (e.g., if room boundaries are inferred from other data).  
- **Tool Reordering:** The evidence does not confirm whether steps like `weld_endpoints` or `stitch_sheets` are strictly required for `build_floor_slabs`, though they are used in this instance.  

**Cited Evidence:**  
- Trajectory R13 shows `trace_rooms` (step 3) and `build_wall_footprints` (step 2) precede `build_floor_slabs` (step 4).  
- The `process_score` increments only after each required operation, validating the dependency chain.  
- The terminal `publication_accepted` confirms `floor_slabs` is sufficient for delivery.  

**Ruled Out Possibilities:**  
- Building `floor_slabs` without `room_boundaries` (e.g., skipping `trace_rooms`) is invalid in this context, as the trajectory includes `room_boundaries` as a prerequisite.  
- Reordering steps like `build_floor_slabs` before `trace_rooms` would void the candidate, as seen in the irreversible failure of repeated operations.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: **Floor Slab Construction as a Mandatory Final Step**

**Supported Rules:**  
1. **Required Output Dependency**: The deliverable "floor_slabs" must be explicitly generated via the `build_floor_slabs` tool before invoking `publish`.  
   - **Applicability**: This rule applies to all instances where the target output is `floor_slabs` and the required deliverable is "Deliver the floor slab for every enclosed room."  
   - **Observation**: In trajectory R15, the `build_floor_slabs` tool was omitted, leading to a rejected publication despite completing other steps. This confirms that the absence of `floor_slabs` invalidates the deliverable.  

2. **Order of Operations**: Wall-related processing (e.g., `extrude_walls`, `build_wall_footprints`) must precede `build_floor_slabs` to ensure structural alignment.  
   - **Applicability**: This rule applies when wall solids or footprints are prerequisites for floor slab construction.  
   - **Observation**: Trajectory R15 included `extrude_walls` but skipped `build_floor_slabs`, indicating a potential dependency chain. However, the absence of explicit dependencies in the tool descriptions leaves this as an untested possibility.  

**Unresolved Cases:**  
- **Alternative Pathways**: Could `floor_slabs` be derived implicitly from other outputs (e.g., `wall_solids`)? The evidence rules this out, as `floor_slabs` is only produced by `build_floor_slabs`.  
- **Tool Reusability**: The `build_floor_slabs` tool is single-use and cannot be reapplied if skipped, as noted in the public instructions.  

**Caveats:**  
- A single trajectory (R15) cannot establish an "always" rule, but it confirms that omitting `build_floor_slabs` leads to rejection.  
- The sequence of wall processing steps (e.g., `extrude_walls` → `build_wall_footprints`) may or may not be strictly required, as the process score stagnated after `extrude_walls`.  

**Conclusion:**  
The trajectory demonstrates that `build_floor_slabs` is a critical, non-derivable step for the deliverable. Future tasks must include this tool to ensure success, while respecting the single-use constraint.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: Floor-Plan Completion Sequence

**Supported Rules:**  
1. **Trace Rooms First:** `trace_rooms` must precede `build_floor_slabs` to establish room boundaries for slab construction.  
2. **Door Position Resolution:** `resolve_door_positions` must occur before `cut_openings` to ensure openings are correctly located.  
3. **Final Publication:** `publish` requires all intermediate outputs (`floor_slabs`, `walls_with_openings`, `room_boundaries`, etc.) to be present.  

**Applicability:**  
This sequence applies when starting stock includes `assembled_plan`, `wall_solids`, `wall_network`, and `split_axes`, and when the target deliverable is a complete model with door openings.  

**Unresolved Cases:**  
- **Alternative Orders:** Could `build_floor_slabs` be performed after `cut_openings`? The evidence does not rule this out, but the trajectory’s success relies on the tested sequence.  
- **Missing Dependencies:** If `wall_solids` are absent, `extrude_walls` would be required, but this case assumes starting stock includes them.  

**Evidence Rules Out:**  
- Cutting openings without resolved door positions (`door_positions`) is invalid. The trajectory’s `cut_openings` step depends on prior `resolve_door_positions`.  

**Citation:** Trajectory `R16` (FP07) demonstrates this sequence’s validity, but generalization requires further testing.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill:  
**"If room_boundaries are available, then build_floor_slabs can be executed to produce the required output. This is supported by the trajectory where trace_rooms was performed first, leading to the successful creation of floor_slabs. Other steps like split_intersections and weld_endpoints may be part of different workflows but are not prerequisites for this specific task."**  

### Observations:  
- **Traced Rooms → Floor Slabs**: The trajectory shows that `trace_rooms` (step 4) produces `room_boundaries`, which is a prerequisite for `build_floor_slabs` (step 5). This aligns with the dependency where room boundaries define the spatial limits for floor slabs.  
- **Untested Possibility**: The sequence of `split_intersections` and `weld_endpoints` (steps 1–2) might be part of a broader wall-network preparation, but their absence does not invalidate the success of `build_floor_slabs`. This suggests they are not strictly required for the floor-slab task.  
- **Ruled Out**: The evidence rules out the possibility that `build_floor_slabs` could be executed without `room_boundaries`, as the trajectory’s success hinges on `room_boundaries` being available before this step.  

### Alternative Explanations:  
- **Other Dependencies**: While `wall_network` (from step 2) or `wall_footprints` (step 3) might indirectly influence floor-slab geometry, the trajectory does not confirm their necessity.  
- **Tool Order Flexibility**: The workflow assumes `trace_rooms` precedes `build_floor_slabs`, but other valid sequences (e.g., using `wall_solids` or `door_positions`) could exist, though they are untested in this instance.  

This skill applies to cases where `room_boundaries` are explicitly available, but does not generalize to all scenarios (e.g., where room boundaries are derived from alternative methods).
</trajectory_skill>