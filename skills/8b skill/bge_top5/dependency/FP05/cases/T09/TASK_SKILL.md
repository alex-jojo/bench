<trajectory_skill id="R02">


### Provisional Skill: Floor Slab Construction Dependency Chain  
**Rule**: To produce `floor_slabs`, the following steps must be executed in sequence:  
1. **Stitch sheets** (`stitch_sheets`) to create `assembled_plan`.  
2. **Extract wall axes** (`extract_wall_axes`) to generate `wall_axes`.  
3. **Split intersections** (`split_intersections`) to derive `split_axes`.  
4. **Weld endpoints** (`weld_endpoints`) to form `wall_network`.  
5. **Build wall footprints** (`build_wall_footprints`) to obtain `wall_footprints`.  
6. **Trace rooms** (`trace_rooms`) to identify `room_boundaries`.  
7. **Build floor slabs** (`build_floor_slabs`) using `room_boundaries` and `wall_footprints`.  
8. **Publish** (`publish`) the final deliverable.  

**Observations**:  
- The trajectory (R02) confirms this chain is valid, with each step’s output enabling the next (e.g., `assembled_plan` → `wall_axes` → `split_axes` → `wall_network`).  
- The `floor_slabs` output is only available after `trace_rooms` and `build_wall_footprints`, ruling out alternative paths that skip these steps.  

**Unresolved Case**:  
- The order of `build_wall_footprints` (step 5) and `trace_rooms` (step 6) is critical. While the trajectory shows `build_wall_footprints` precedes `trace_rooms`, alternative workflows might prioritize `trace_rooms` first, but this would void the chain (as `trace_rooms` depends on `wall_network` from `weld_endpoints`).  

**Applicability**:  
This chain applies to instances where `floor_slabs` are the target output and the starting stock includes `east_metric`, `source_sheets`, and `west_metric`.  

**Citation**: Trajectory R02 (FP05) demonstrates the chain’s validity, with `floor_slabs` successfully published after all prerequisites.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Floor-Plan Completion Sequence  
**Supported Rules:**  
1. **Extrude walls first** to generate `wall_solids` (required for `cut_openings`).  
2. **Resolve door positions** (`resolve_door_positions`) before cutting openings (`cut_openings`) to ensure accurate placement.  
3. **Trace rooms** (`trace_rooms`) before building floor slabs (`build_floor_slabs`) to define room boundaries.  
4. **Publish** only after all components (`walls_with_openings`, `floor_slabs`, `room_boundaries`, etc.) are complete.  

**Applicability:**  
This sequence is valid for workflows where the starting stock includes `assembled_plan`, `wall_network`, and calibration outputs (`east_metric`, `west_metric`). It assumes wall footprints and axes are pre-processed.  

**Unresolved Cases:**  
- **Alternative order:** Could `trace_rooms` be performed after `build_floor_slabs`? The evidence does not rule this out, but the trajectory shows `trace_rooms` precedes `build_floor_slabs`, suggesting room boundaries are prerequisites for floor slabs.  
- **Missing steps:** If `split_intersections` or `weld_endpoints` were required, their absence in the trajectory does not invalidate this skill, as they may have been part of the starting stock.  

**Citations:**  
- Trajectory `R09` demonstrates successful completion via this sequence, with `process_score` reaching 1.0 upon publication.  
- The terminal `task_success: true` confirms the deliverable met requirements.  

**Note:** This skill is context-specific to the provided instance and does not generalize to all floor-plan workflows.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Sequential Processing for Floor Slabs  
**Supported Rules**:  
1. **Dependency Chain**: `split_intersections → weld_endpoints → build_wall_footprints → trace_rooms → build_floor_slabs` is required to generate `floor_slabs` for enclosed rooms.  
2. **Calibration Prerequisite**: `assembled_plan`, `east_metric`, and `west_metric` (from starting_stock) must be available to validate spatial alignment before `trace_rooms` and `build_floor_slabs`.  
3. **Single-Use Constraints**: Tools like `split_intersections` and `weld_endpoints` cannot be reused once completed, as their outputs (`split_axes`, `wall_network`) are consumed in subsequent steps.  

**Observations**:  
- The trajectory successfully achieves `floor_slabs` via the above chain, with each step contributing to the `process_score` (0.166 → 1.0).  
- `trace_rooms` (step 4) depends on `wall_network` (from `weld_endpoints`) and `wall_footprints` (step 3) to define room boundaries.  
- `build_floor_slabs` (step 5) requires `room_boundaries` (from `trace_rooms`) and `wall_footprints` to construct slabs.  

**Untested Possibilities**:  
- Could `split_intersections` or `weld_endpoints` be omitted in alternative workflows?  
- Might `trace_rooms` be replaced by another tool (e.g., `extract_wall_axes`) for room identification?  

**Evidence Rules Out**:  
- The sequence `split_intersections → weld_endpoints → build_wall_footprints` is critical for creating valid `wall_network` and `wall_footprints`, which are prerequisites for `trace_rooms` and `build_floor_slabs`.  
- The starting_stock’s `assembled_plan` and calibration outputs (`east_metric`, `west_metric`) are irreplaceable for aligning spatial data.  

**Reservations**:  
- This skill applies to cases with pre-existing `assembled_plan` and calibration data. Variants without these may require additional steps (e.g., `stitch_sheets`).  
- The success of `build_floor_slabs` assumes `room_boundaries` are correctly derived from `trace_rooms`, which may vary in edge cases (e.g., irregular room shapes).  

**Citation**: Trajectory `R12` (FP05) demonstrates this skill with `task_success`: true.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Floor Slab Construction Sequence  
**Supported Rules**:  
1. **Dependency Chain**: To produce `floor_slabs`, the following steps must be executed in sequence:  
   - `weld_endpoints` → `wall_network` (required for wall construction).  
   - `build_wall_footprints` → `wall_footprints` (foundation for walls).  
   - `trace_rooms` → `room_boundaries` (defines room enclosures).  
   - `build_floor_slabs` (final output).  
2. **Publication Requirement**: `floor_slabs` must be present in the inventory to trigger `publish`.  

**Applicability**:  
This sequence is valid for work orders requiring `floor_slabs` as the deliverable, given starting stock including `assembled_plan`, `split_axes`, and calibrated sheets (`east_metric`, `west_metric`).  

**Unresolved Cases**:  
- **Alternative Path**: Could `calibrate_mosaic` (assembled drawing calibration) precede `weld_endpoints`? The trajectory does not test this, but the evidence confirms `assembled_plan` was already available in starting stock.  
- **Skippable Steps**: Is `split_intersections` or `extract_wall_axes` required? The trajectory skips these, but their absence is not ruled out in other contexts.  

**Observations**:  
- Trajectory `R18` confirms success via sequential processing, with each step contributing to the process score (0.2 → 1.0).  
- `publish` was accepted only after `floor_slabs` was generated, validating the final dependency.  

**Caveat**: This skill is provisional and applies to the specific instance. Other work orders may require additional steps or differ in order.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Wall and Floor Completion Dependency  
**Rule:** To achieve a valid `complete_model`, calibrate both fragments (`calibrate_east_sheet`, `calibrate_west_sheet`), stitch sheets (`stitch_sheets`), extract and split wall axes (`extract_wall_axes`, `split_intersections`), weld endpoints (`weld_endpoints`), **then** extrude walls into solids (`extrude_walls`), resolve door positions (`resolve_door_positions`), cut openings (`cut_openings`), and build floor slabs (`build_floor_slabs`).  

**Applicability:** This sequence is required when the starting inventory includes `source_sheets` and one calibrated fragment (`west_metric`). The trajectory **R19** confirms this dependency: steps 1–5 establish the wall network but omit critical operations (`extrude_walls`, `resolve_door_positions`, `cut_openings`, `build_floor_slabs`), leading to a **publication rejection** (step 6).  

**Unresolved Cases:**  
- **Alternative Explanation:** Could `assembled_plan` alone suffice for `complete_model`? The terminal outcome rules this out, as `publish` failed despite `assembled_plan` being available.  
- **Untested Possibility:** If `metric_mosaic` (from `calibrate_mosaic`) were included, would it resolve missing calibration? The trajectory does not test this, so it remains unverified.  

**Caveat:** A single trajectory cannot confirm an "always" rule. This skill applies to cases where `source_sheets` and one metric fragment are present, but missing steps may invalidate the deliverable.
</trajectory_skill>