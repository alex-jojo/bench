<trajectory_skill id="R03">


### Provisional Skill:  
**Sequence Rule for Floor Slab Construction**  
To produce `floor_slabs`, the following steps must be executed in order:  
1. **Split intersections** (`split_intersections`) to prepare wall axes for network formation.  
2. **Weld endpoints** (`weld_endpoints`) to create a coherent wall network (`wall_network`).  
3. **Trace rooms** (`trace_rooms`) to identify room boundaries (`room_boundaries`).  
4. **Build floor slabs** (`build_floor_slabs`) using the traced room boundaries.  

**Applicability**:  
This sequence is valid when the starting inventory includes `assembled_plan`, `metric_mosaic`, `source_sheets`, and `wall_axes`, but requires splitting axes and welding endpoints to derive `wall_network` before room tracing.  

**Unresolved Cases**:  
- If `wall_network` is already present (e.g., from prior processing), steps 1–3 may be skipped.  
- Alternative paths (e.g., using `wall_solids` directly) are not tested here.  

**Citation**:  
Trajectory `R03` demonstrates success with this sequence, but a single example does not confirm it as a universal rule. Other workflows might exist depending on inventory or task constraints.
</trajectory_skill>

<trajectory_skill id="R06">


### Skill: **Build Floor Slabs After Wall Network Completion**

#### **Supported Rules**
1. **Mandatory Step**: To fulfill the target of delivering floor slabs for every enclosed room, the `build_floor_slabs` tool must be executed **after** the `weld_endpoints` operation completes. This is inferred from the trajectory's failure to produce `floor_slabs` despite completing wall-related operations (`wall_network`).  
   - **Applicability**: Valid only when `wall_network` is present in the inventory and `floor_slabs` is required as the deliverable.  
   - **Evidence**: The trajectory (R06) completed `weld_endpoints` but skipped `build_floor_slabs`, leading to a publication rejection. This rules out the possibility of deriving `floor_slabs` from earlier outputs like `assembled_plan` or `metric_mosaic`.  

2. **Single-Use Constraint**: Repeating `build_floor_slabs` or using it with missing inputs (e.g., no `wall_network`) would void the candidate, as per the public instructions.  

#### **Unresolved Cases**
- **Alternative Path**: Could `floor_slabs` be generated indirectly via `calibrate_mosaic` or `stitch_sheets`? The evidence does not support this, as these tools produce calibration outputs, not structural elements.  
- **Tool Dependency**: The trajectory’s failure does not confirm whether `build_floor_slabs` requires additional inputs (e.g., room boundaries or door positions).  

#### **Citations**
- **Trajectory R06**: Steps 1–3 completed wall network operations but omitted `build_floor_slabs`, resulting in a rejected publication.  
- **Tool Constraints**: The `build_floor_slabs` tool is explicitly listed as producing `floor_slabs`, which is the required output for the work order.  

This skill is provisional and applies only to instances where the workflow includes wall network creation but lacks explicit floor slab generation.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Floor-Plan Model Assembly Sequence  
**Supported Rules:**  
1. **Door Position Resolution First:** `resolve_door_positions` must precede `cut_openings` to locate openings in model coordinates.  
2. **Room Boundaries Define Scope:** `trace_rooms` generates `room_boundaries`, which is a prerequisite for `build_floor_slabs` to create floor slabs aligned with enclosed spaces.  
3. **Wall Network to Solids:** `weld_endpoints` (implicit via `wall_network`) and `extrude_walls` (from `wall_footprints`) are required to produce `wall_solids`, which are then modified by `cut_openings` to include door openings.  
4. **Calibration Dependency:** `metric_mosaic` (from `assembled_plan` and `source_sheets`) is a foundational output for subsequent steps, ensuring geometric consistency.  

**Applicability:**  
This sequence applies when starting stock includes `assembled_plan`, `split_axes`, `wall_axes`, `wall_network`, and `metric_mosaic`. The workflow assumes wall footprints and room boundaries are already derived from the plan.  

**Unresolved Cases:**  
- **Alternative Order for Walls:** Could `build_wall_footprints` be deferred if wall axes are derived from `split_axes`? The evidence does not rule this out, as `wall_footprints` is explicitly used in `extrude_walls`.  
- **Floor Slabs Dependency:** `build_floor_slabs` requires `room_boundaries`, but the trajectory assumes this is already available from `trace_rooms`. If `room_boundaries` were missing, `build_floor_slabs` would fail.  

**Cited Trajectory:**  
- **R10** demonstrates the sequence from `resolve_door_positions` to `publish`, with all intermediate outputs validated in `available_outputs`. The terminal `publication_accepted` confirms the workflow’s efficacy under these conditions.  

**Note:** This skill is context-specific to the instance’s starting stock and cannot generalize to scenarios lacking `assembled_plan` or `metric_mosaic`.
</trajectory_skill>

<trajectory_skill id="R11">


### Skill: Floor Slab Construction Sequence  
**Supported Rule**: To produce `floor_slabs`, the sequence `weld_endpoints → trace_rooms → build_floor_slabs` is required.  
- **Applicability**: Valid in this instance where `starting_stock` included `assembled_plan`, `metric_mosaic`, `source_sheets`, `split_axes`, and `wall_axes`. The trajectory successfully generated `room_boundaries` via `trace_rooms` after `weld_endpoints` created `wall_network`, enabling `build_floor_slabs` to complete.  
- **Unresolved Cases**: Alternative methods (e.g., using `extract_wall_axes` or `resolve_door_positions` to derive room boundaries) remain untested in this context. The evidence does not rule out other workflows, but the observed success of this sequence establishes it as a valid path.  
- **Citation**: Trajectory `R11` (steps 1–3) demonstrates this sequence achieving the target output `floor_slabs` without conflicts.
</trajectory_skill>

<trajectory_skill id="R15">


### Skill: **Floor Slab Construction Dependency**  
**Supported Rule**: To fulfill the work order requiring `floor_slabs`, the `build_floor_slabs` tool must be executed **after** `trace_rooms` and `extrude_walls` to ensure room boundaries and wall solids are available as prerequisites.  

**Applicability**:  
- **Required**: `trace_rooms` (to generate `room_boundaries`) and `extrude_walls` (to produce `wall_solids`) must complete before `build_floor_slabs`.  
- **Excluded**: The trajectory in **R15** failed because `floor_slabs` was never generated, proving that omitting `build_floor_slabs` invalidates the deliverable.  

**Unresolved Cases**:  
- **Alternative**: Could `floor_slabs` be derived from other tools (e.g., `calibrate_mosaic`)? No, as `metric_mosaic` does not produce floor slabs.  
- **Untested Possibility**: If `wall_network` or `split_axes` were used instead of `build_floor_slabs`, would that suffice? The evidence rules this out, as `floor_slabs` is explicitly required.  

**Citation**: Trajectory **R15** demonstrates that missing `build_floor_slabs` leads to publication rejection, confirming its necessity.
</trajectory_skill>