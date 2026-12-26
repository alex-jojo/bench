<trajectory_skill id="R03">


### Provisional Skill: Room Floor Slab Workflow

**Supported Rule:**  
To deliver floor slabs for enclosed rooms (`floor_slabs`), the following sequence is required:  
1. **Extract wall axes** (`extract_wall_axes`) to define structural lines.  
2. **Split intersections** (`split_intersections`) to resolve crossings in axes.  
3. **Weld endpoints** (`weld_endpoints`) to form connected wall networks (`wall_network`).  
4. **Trace rooms** (`trace_rooms`) to identify room boundaries (`room_boundaries`).  
5. **Build floor slabs** (`build_floor_slabs`) using room boundaries as input.  
6. **Publish** (`publish`) when `floor_slabs` is confirmed in inventory.  

**Applicability:**  
This workflow applies when the starting inventory includes `assembled_plan` and `metric_mosaic` (as in trajectory R03). The steps rely on processing wall geometry before slab generation, ensuring room boundaries are derived from a resolved wall network.  

**Unresolved Cases:**  
- **Untested possibilities:** Could `calibrate_east_sheet`/`calibrate_west_sheet` or `extrude_walls` be bypassed if `metric_mosaic` already encodes sufficient spatial data?  
- **Evidence rules out:** Directly building `floor_slabs` without prior `trace_rooms` (as `room_boundaries` are explicitly required for slab placement).  

**Observations from R03:**  
- All steps earned reward 1, confirming their necessity for task success.  
- `process_score` incremented with each required operation, validating the sequence.  
- Final submission succeeded only after `floor_slabs` was confirmed in inventory.  

**Alternative Explanations:**  
Other trajectories might bypass `split_intersections` if axes are pre-resolved, or use `stitch_sheets` to derive `assembled_plan` first. However, R03’s success confirms this specific dependency chain for the given starting stock.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Floor-Plan Model Assembly Workflow

**Supported Rules:**  
- **Dependency Chain for Walls:**  
  `weld_endpoints` → `trace_rooms` → `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings`  
  *Observations (R10):* All steps in this chain were executed sequentially, producing `wall_network`, `room_boundaries`, `wall_solids`, and `walls_with_openings` required for the deliverable.  

- **Floor Slab Integration:**  
  `build_floor_slabs` must follow `trace_rooms` to ensure room boundaries are defined before slab creation.  
  *Observations (R10):* `floor_slabs` was generated after `room_boundaries` (step 3).  

- **Publication Trigger:**  
  `publish` is valid only when `floor_slabs` and `walls_with_openings` are confirmed.  
  *Observations (R10):* Submission occurred after all required outputs were present (step 8).  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Untested:** Reordering `trace_rooms` and `weld_endpoints` (dependency order not validated).  
- **Ruled Out:** Need for `calibrate_east_sheet`/`calibrate_west_sheet` (starting_stock already included `metric_mosaic`, implying calibration was precompleted).  

**Alternative Explanations:**  
- `stitch_sheets` or `split_intersections` might be bypassed if `assembled_plan` is prevalidated (not tested here).  
- `extrude_walls` could theoretically precede `resolve_door_positions` if door coordinates are model-independent (not confirmed).  

**Caveat:** This trajectory does not confirm universal dependencies—only the specific sequence that succeeded here.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Floor-Plan Model Assembly Workflow

**Supported Rules:**  
1. **Room Boundary Identification First:** `trace_rooms` must precede floor slab construction (`build_floor_slabs`) to define spatial boundaries for flooring.  
2. **Wall Network to Solids Pipeline:** `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` is required to generate walls with openings.  
3. **Publication Dependency:** `publish` is only valid when `floor_slabs`, `walls_with_openings`, and `assembled_plan` are confirmed in inventory.  

**Applicability:**  
- Observed in trajectory **R12** (successful outcome).  
- Starting_stock included `wall_network`, which enabled `extrude_walls` without prior `build_wall_footprints` (suggesting `wall_network` may implicitly satisfy wall footprint requirements).  

**Unresolved Cases:**  
- **Untested Possibility:** Could `split_intersections` or `weld_endpoints` have been used to refine wall axes/network before extrusion? (Not required in this case but not ruled out.)  
- **Evidence-Ruled Out:** Reusing `source_sheets` directly for publication is invalid, as `assembled_plan` and `metric_mosaic` were required for acceptance.  

**Alternative Explanations:**  
- The `wall_network` in starting_stock might have been generated via unstated prior steps (e.g., `stitch_sheets` + `split_intersections`).  
- `resolve_door_positions` could theoretically precede `cut_openings`, but this trajectory confirms the observed order as valid.  

**Caveat:** This sequence is provisional; dependencies may vary across instances.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Floor-Plan Model Completion

**Supported Rule**:  
To deliver a complete floor-plan model with rooms, walls, and door openings, the sequence `extrude_walls → resolve_door_positions → cut_openings → publish` is effective when starting from an inventory containing `assembled_plan`, `floor_slabs`, `wall_network`, and `split_axes`. This chain produces `walls_with_openings`, which, combined with pre-existing `floor_slabs`, satisfies the required output `complete_model`.

**Applicability**:  
- **Observations**: Trajectory **R19** confirmed that `extrude_walls` (generating `wall_solids`), `resolve_door_positions` (producing `door_positions`), and `cut_openings` (yielding `walls_with_openings`) were necessary to fulfill the deliverable. The `publish` step succeeded only after all required artifacts were present.  
- **Inventory Context**: Pre-existing `assembled_plan`, `floor_slabs`, and `wall_network` (from `starting_stock`) eliminated the need for calibration, stitching, or room-tracing steps.  

**Unresolved Cases**:  
- **Untested Possibilities**: Alternative paths (e.g., reusing `wall_footprints` instead of `extrude_walls`) or different orderings of `resolve_door_positions` and `cut_openings` are not ruled out by this evidence.  
- **Constraints**: This rule applies only when `assembled_plan`, `floor_slabs`, and `wall_network` are already present. If these are missing, calibration (`calibrate_east_sheet`, `calibrate_west_sheet`, `stitch_sheets`) or room-tracing (`trace_rooms`) might be required.  

**Caveat**: A single trajectory cannot establish universal dependencies. This skill is provisional and context-specific to the starting_stock of **R19**.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: Floor-Plan Model Completion

**Supported Rule**:  
To deliver a complete floor-plan model with rooms, floors, and walls including scheduled door openings, the required sequence involves:  
1. **`build_wall_footprints`** (to create wall foundations)  
2. **`extrude_walls`** (to generate full-height wall solids)  
3. **`resolve_door_positions`** (to locate openings in model coordinates)  
4. **`cut_openings`** (to finalize wall solids with openings)  
5. **`publish`** (once all required artifacts are confirmed).  

**Applicability**:  
- The starting inventory included `floor_slabs`, `assembled_plan`, and `wall_network`, but `walls_with_openings` was missing. The trajectory explicitly filled this gap by executing the above steps.  
- The `publish` step succeeded only after `walls_with_openings` was produced, confirming it as a required artifact for `complete_model`.  

**Unresolved Cases**:  
- **Untested**: Whether `build_wall_footprints` could be skipped if `wall_network` sufficed (not tested here).  
- **Evidence Rules Out**: Reusing `wall_solids` from prior steps (e.g., `extrude_walls` was required despite `wall_solids` being in starting_stock, implying it was incomplete or outdated).  

**Trajectory ID**: R20  
**Observation**: The process_score increased incrementally with each required operation, peaking at 1.0 upon successful publication.
</trajectory_skill>