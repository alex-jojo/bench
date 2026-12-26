<trajectory_skill id="R02">


### Provisional Skill: Floor Slab Generation Workflow

**Supported Rules**  
For tasks requiring `floor_slabs` delivery:  
1. **Wall Network Construction**:  
   - Extract wall axes (`extract_wall_axes`) → split intersections (`split_intersections`) → weld endpoints (`weld_endpoints`) to form a connected wall network (`wall_network`).  
   - *Observation R02*: These steps enabled `wall_footprints` creation (Step 4) and subsequent room boundary identification (Step 5).  

2. **Room Boundary Dependency**:  
   - `trace_rooms` requires `wall_network` and `assembled_plan` (from starting_stock).  
   - *Observation R02*: `room_boundaries` were generated after `wall_network` (Step 5), enabling `build_floor_slabs` (Step 6).  

3. **Submission Triggers**:  
   - `publish` succeeds only when `floor_slabs` and all prerequisite outputs (e.g., `room_boundaries`, `wall_footprints`) are confirmed.  
   - *Observation R02*: Submission (Step 7) occurred after `floor_slabs` were explicitly listed in `available_outputs`.  

**Unresolved Cases**  
- **Untested Alternatives**:  
  - Could `calibrate_east_sheet`/`calibrate_west_sheet` be bypassed if `metric_mosaic` (from starting_stock) already provides sufficient calibration?  
  - *Evidence*: Trajectory R02 did not use these tools, but starting_stock included `metric_mosaic` (produced by `calibrate_mosaic`).  

- **Ruled-Out Possibilities**:  
  - Repeating prior operations (e.g., re-running `extract_wall_axes`) is invalid and voids the candidate.  
  - *Evidence*: Trajectory R02’s steps never reused completed operations, adhering to single-use rules.  

**Applicability**  
This workflow applies to tasks where `assembled_plan` and `metric_mosaic` are preloaded, and `floor_slabs` are the target. Alternative paths (e.g., recalibrating fragments) remain untested but are not contradicted by this evidence.  

**Trajectory Reference**  
- *R02*: Confirmed dependencies: `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `build_wall_footprints` → `trace_rooms` → `build_floor_slabs` → `publish`.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: Floor Slab Construction Dependency

**Supported Rule**:  
To deliver `floor_slabs` for enclosed rooms, the `build_floor_slabs` operation must be executed **after** `wall_network` and `wall_footprints` are confirmed in the inventory. This is inferred from the trajectory where `build_wall_footprints` (producing `wall_footprints`) and `weld_endpoints` (producing `wall_network`) were completed, but `build_floor_slabs` was omitted, leading to a failed publication.

**Applicability**:  
- **Required Prerequisites**:  
  - `wall_network` (from `weld_endpoints`)  
  - `wall_footprints` (from `build_wall_footprints`)  
  - `room_boundaries` (implied by `trace_rooms`, though untested in this trajectory)  

- **Critical Missing Step**:  
  The trajectory failed because `build_floor_slabs` was never called, despite `wall_footprints` and `wall_network` being present. This confirms that `build_floor_slabs` is a required operation for the deliverable `floor_slabs`.

**Unresolved Cases**:  
- Whether `room_boundaries` (from `trace_rooms`) is a prerequisite for `build_floor_slabs` remains untested. The evidence does not rule out this dependency, as `trace_rooms` was not executed in this trajectory.  
- The role of `split_axes` (from `split_intersections`) in enabling `build_floor_slabs` is unclear but not ruled out.

**Observations from Trajectory R07**:  
- `publish` failed because `floor_slabs` was not in the inventory.  
- `build_floor_slabs` was never invoked, even though its prerequisites (`wall_network`, `wall_footprints`) were present.  
- The starting stock included `assembled_plan` and `metric_mosaic`, but these were not used in the steps leading to the failed delivery.  

**Alternative Explanations**:  
- If `trace_rooms` is required to define room boundaries before `build_floor_slabs`, its omission could also explain the failure. However, this is speculative and not confirmed by the trajectory.  

**Actionable Insight**:  
Always invoke `build_floor_slabs` after confirming `wall_network` and `wall_footprints` are in the inventory, and ensure `room_boundaries` (via `trace_rooms`) is completed if required.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Floor Slab Fabrication Workflow  
**Rule**: To deliver floor slabs for enclosed rooms, first weld wall endpoints into a network (`weld_endpoints`), then build wall footprints (`build_wall_footprints`), trace room boundaries (`trace_rooms`), and finally construct floor slabs (`build_floor_slabs`). Submit only when `floor_slabs` is confirmed.  

**Applicability**:  
- **Observations from R12**: The trajectory successfully completed `weld_endpoints` → `build_wall_footprints` → `trace_rooms` → `build_floor_slabs` in sequence, with each step's output enabling the next. The `floor_slabs` artifact was required for submission (`publish`).  
- **Dependencies**: `weld_endpoints` (wall_network) → `build_wall_footprints` (wall_footprints) → `trace_rooms` (room_boundaries) → `build_floor_slabs` (floor_slabs).  

**Unresolved Cases**:  
- **Untested Possibility**: Could `trace_rooms` be skipped if room boundaries are inferred from `assembled_plan` or `split_axes`? The evidence does not rule this out but does not confirm it either.  
- **Excluded Pathways**: Calibration steps (`calibrate_east_sheet`, `calibrate_west_sheet`, `calibrate_mosaic`) and sheet-stitching (`stitch_sheets`) were not needed here, as `assembled_plan` and `metric_mosaic` were already in `starting_stock`.  

**Constraints**: This rule applies only when `assembled_plan`, `wall_axes`, and `split_axes` are pre-existing (as in R12). Alternative workflows may exist for cases where these inputs are missing.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Floor-Plan Model Assembly

**Supported Rules**  
1. **Wall Network Initialization**: `weld_endpoints` must precede wall footprint operations (`build_wall_footprints`) to establish connected wall segments.  
2. **Wall Solids Pipeline**: `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` is required to generate `walls_with_openings`.  
3. **Floor Slab Dependency**: `build_floor_slabs` requires `room_boundaries` (produced by `trace_rooms`), which depends on `walls_with_openings`.  
4. **Publication Readiness**: `publish` succeeds only when `floor_slabs` and `walls_with_openings` are confirmed in inventory.  

**Applicability**  
- Observed in trajectory **R14** with starting_stock: `assembled_plan`, `split_axes`, `wall_axes`.  
- Confirmed dependencies: `weld_endpoints` → `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` → `trace_rooms` → `build_floor_slabs` → `publish`.  

**Unresolved Cases**  
- **Untested Possibility**: Could `trace_rooms` be executed before `cut_openings`? The evidence does not rule this out, but the observed sequence prioritizes door positioning before room boundary analysis.  
- **Alternative Paths**: `stitch_sheets` or `calibrate_mosaic` were not used here, but their necessity depends on whether `assembled_plan` and `metric_mosaic` are sufficient for publication.  

**Caveats**  
- A single trajectory cannot confirm universal rules (e.g., `weld_endpoints` might be redundant if `wall_axes` are already connected).  
- Repeating steps (e.g., re-running `extrude_walls`) would void the candidate, as per the "single-use processing" rule.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill for Floor-Plan Model Completion

**Supported Rule:**  
To deliver the complete_model (room floors and walls with door openings), perform the sequence:  
1. **`extrude_walls`** → produces `wall_solids` (required for door positioning).  
2. **`resolve_door_positions`** → locates door coordinates using `wall_solids`.  
3. **`cut_openings`** → applies door positions to `wall_solids`, producing `walls_with_openings`.  
4. **`trace_rooms`** → identifies room boundaries for floor slab alignment.  
5. **`build_floor_slabs`** → constructs floors using room boundaries.  
6. **`publish`** → exports the deliverable only when `floor_slabs` and `walls_with_openings` are confirmed in inventory.  

**Applicability:**  
- Trajectory **R16** successfully followed this sequence, achieving `task_success`.  
- Starting_stock already included `wall_footprints`, `wall_network`, and `assembled_plan`, bypassing earlier calibration/stitching steps (e.g., `stitch_sheets`, `calibrate_east_sheet`).  

**Unresolved Cases:**  
- **Untested Possibility:** Could `trace_rooms` be deferred until after `cut_openings`? The evidence does not rule this out.  
- **Alternative Paths:** Calibration steps (`calibrate_mosaic`, `calibrate_west_sheet`) were not required here, as `metric_mosaic` was already in starting_stock.  

**Observations from R16:**  
- `process_score` incremented with each required operation (extrude_walls, cut_openings, build_floor_slabs).  
- `publish` was only called after all artifacts (`walls_with_openings`, `floor_slabs`) were confirmed.  

**Note:** This rule is provisional and context-dependent. It does not claim universality but reflects the validated dependencies in this instance.
</trajectory_skill>