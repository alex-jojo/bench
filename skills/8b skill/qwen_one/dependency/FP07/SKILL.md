

### Skill: **Wall and Floor Model Construction Pipeline**

#### **Supported Rules**  
1. **Sheet Alignment → Wall Axes → Network → Footprints**  
   - **`stitch_sheets`** → **`extract_wall_axes`** → **`split_intersections`** → **`weld_endpoints`** → **`build_wall_footprints`**  
   - *Applies to all trajectories requiring wall solids or footprints. Ensures geometric consistency across fragments.*  

2. **Room Boundaries → Floor Slabs (or Wall Extrusion)**  
   - **`trace_rooms`** → **`build_floor_slabs`** (for floor targets)  
   - **`trace_rooms`** → **`extrude_walls`** → **`resolve_door_positions`** → **`cut_openings`** (for wall-openings targets)  
   - *Conditional on target output: floor slabs require direct slab construction, while walls need extrusion and door-cutting.*  

3. **Validation Before Publication**  
   - **`inspect`** (implicit via `available_outputs`) ensures all prerequisites (e.g., `room_boundaries`, `door_positions`, `wall_solids`) are present before **`publish`**.  
   - *Failure to validate leads to publication rejections (e.g., R02, R04, R07).*  

#### **Unresolved Cases**  
- **Ambiguity in Door Positioning**:  
  - Trajectories like **R05** and **R11** fail at `resolve_door_positions` despite prior steps.  
  - Possible causes: missing `wall_network` or `room_boundaries` (R05) or incomplete axis processing (R11).  
  - *Rule: Ensure `wall_network` and `room_boundaries` are fully processed before resolving door positions.*  

- **Alternative Paths for Floor Slabs**:  
  - R08 fails to publish `floor_slabs` without `wall_footprints` (missing `build_wall_footprints`).  
  - *Rule: `build_wall_footprints` is mandatory for `trace_rooms` and subsequent floor slab construction.*  

#### **Applicability**  
- **Use Case 1**: Floor Plan with Slabs  
  - Steps: `stitch_sheets` → `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `build_wall_footprints` → `trace_rooms` → `build_floor_slabs` → `publish`.  
- **Use Case 2**: Wall Model with Openings  
  - Steps: `stitch_sheets` → `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `build_wall_footprints` → `extrude_walls` → `trace_rooms` → `resolve_door_positions` → `cut_openings` → `publish`.  

#### **Key Insight**  
- **Interdependency of Outputs**: Missing intermediate steps (e.g., `wall_network`, `wall_solids`) invalidates downstream operations. Always verify `available_outputs` before proceeding.  
- **Reusability**: The core sequence (`stitch_sheets` → `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `build_wall_footprints` → `trace_rooms`) is universal, with variations for floor or wall-specific tasks.  

#### **Counterexamples**  
- **R02**: Failed due to missing `walls_with_openings` (skipped `cut_openings`).  
- **R07**: Failed at `publish` due to incomplete `room_boundaries` (missing `trace_rooms`).  
- **R15**: Failed to publish `floor_slabs` due to unprocessed `wall_solids`.  

This skill ensures minimal calls by prioritizing required steps and validating prerequisites, avoiding redundant or missing operations.