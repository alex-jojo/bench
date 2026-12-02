

```markdown
# FP08 Work Order Execution Skill

## Application Procedure
To deliver a complete floor-plan model (`complete_model`) with rooms, floors, and scheduled door openings, follow this sequence:

1. **Calibrate Mosaic**  
   - Execute `calibrate_mosaic` on `assembled_plan` to establish metric alignment.  
   - *Note:* Skip `calibrate_east_sheet`/`calibrate_west_sheet` if `assembled_plan` is already metric-aligned (untested possibility).

2. **Process Wall Geometry**  
   - `extract_wall_axes` → `split_intersections` → `weld_endpoints` (produces `wall_network`)  
   - `build_wall_footprints` (requires `wall_network`)  
   - `extrude_walls` (produces `wall_solids`)  

3. **Define Room Boundaries**  
   - `trace_rooms` (produces `room_boundaries`)  

4. **Generate Floor Slabs**  
   - `build_floor_slabs` (requires `room_boundaries`)  

5. **Prepare Wall Openings**  
   - `resolve_door_positions` (requires `wall_solids`)  
   - `cut_openings` (produces `walls_with_openings`)  

6. **Finalize and Submit**  
   - Use `publish` only when `floor_slabs` and `walls_with_openings` are confirmed in `available_outputs`.

---

## Conditional Rules

### Inventory Requirements
- **Starting Stock:** Must include `assembled_plan` and `wall_footprints` (or `wall_network` if preprocessed).  
- **Intermediate Outputs:** Reuse `wall_network`, `room_boundaries`, and `wall_solids` from prior steps to avoid redundant processing.

### Critical Dependencies
- **`extrude_walls` must precede `cut_openings`** (fails otherwise).  
- **`resolve_door_positions` must precede `cut_openings`** (fails otherwise).  
- **`build_floor_slabs` must follow `trace_rooms`** (fails otherwise).  
- **`publish` requires both `floor_slabs` and `walls_with_openings`** (fails otherwise).

### Exceptions and Uncertainties
- **Untested Possibilities:**  
  - Could `extrude_walls` be skipped if `wall_solids` are already in `starting_stock`?  
  - Could `resolve_door_positions` be bypassed if `door_positions` are precomputed in `starting_stock`?  
  - Could `calibrate_east_sheet`/`calibrate_west_sheet` be omitted if `metric_mosaic` is already validated?  

- **Ruled-Out Cases:**  
  - Repeating `extrude_walls` or `cut_openings` permanently voids the candidate.  
  - Skipping `build_floor_slabs` prevents `complete_model` submission (confirmed in R03/R15).  
  - Publishing without `walls_with_openings` is invalid (confirmed in R04/R09).  

---

## Unresolved Cases
- **Dependency Order:**  
  - Is `trace_rooms` strictly required for `build_floor_slabs`, or could `room_boundaries` be derived from `wall_network`?  
  - Can `split_intersections` be skipped if `wall_network` is already present?  

- **Resource Constraints:**  
  - Impact of `work_units` on processing order (untested).  

- **Alternative Paths:**  
  - Could `cut_openings` be applied to `wall_solids` without prior `resolve_door_positions`?  
  - Could `assembled_plan` bypass `calibrate_mosaic` if already metric-aligned?  

---

## Inventory Validation
- Use `inspect` to confirm:  
  - `episode_completed_operations` includes all prerequisites (e.g., `extrude_walls`, `trace_rooms`).  
  - `available_outputs` contains `floor_slabs`, `walls_with_openings`, and `assembled_plan`.  

- **Submission Rule:**  
  - Only use `publish` when both `floor_slabs` and `walls_with_openings` are confirmed.  
  - Reusing `wall_solids` from `starting_stock` avoids redundant `extrude_walls`.  

```