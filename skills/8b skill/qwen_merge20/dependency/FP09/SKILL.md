

```markdown
# Floor-Plan Model Construction Skill (FP09)

## Application Procedure
1. **Calibrate Fragments**  
   - Execute `calibrate_east_sheet` and `calibrate_west_sheet` to produce `east_metric` and `west_metric`.  
   - Use `stitch_sheets` to create `assembled_plan` from the calibrated fragments.  

2. **Construct Wall Network**  
   - Run `extract_wall_axes` → `split_intersections` → `weld_endpoints` to generate `wall_network`.  
   - This ensures aligned wall axes and resolved intersections for subsequent steps.  

3. **Resolve Door Positions**  
   - Use `resolve_door_positions` with `wall_network` to produce `door_positions`.  
   - This step is **mandatory** for `cut_openings` and publication.  

4. **Trace Rooms and Build Floor Slabs**  
   - Execute `trace_rooms` using `wall_network` to generate `room_boundaries`.  
   - Use `build_floor_slabs` with `room_boundaries` to create `floor_slabs`.  
   - **Note**: `floor_slabs` must be completed **before** `publish`.  

5. **Extrude Walls and Cut Openings**  
   - Run `extrude_walls` to produce `wall_solids`.  
   - Use `cut_openings` with `wall_solids` and `door_positions` to generate `walls_with_openings`.  
   - **Order is critical**: `extrude_walls` must precede `cut_openings`.  

6. **Finalize and Publish**  
   - Confirm inventory includes `floor_slabs`, `walls_with_openings`, and `assembled_plan`.  
   - Use `publish` only when all required outputs are present.  

---

## Conditional Rules
- **Dependency Chain**:  
  - `resolve_door_positions` → `cut_openings` → `walls_with_openings`  
  - `trace_rooms` → `build_floor_slabs` → `floor_slabs`  
  - `weld_endpoints` → `resolve_door_positions` (wall_network is prerequisite)  

- **Single-Use Constraints**:  
  - Repeating any tool (e.g., `extrude_walls`) voids the workflow.  
  - Missing inputs (e.g., `wall_solids` for `cut_openings`) block subsequent steps.  

- **Inventory Requirements**:  
  - `floor_slabs` and `walls_with_openings` are **mandatory** for `publish`.  
  - `wall_network` is required for `resolve_door_positions` and `trace_rooms`.  

---

## Unresolved Cases
- **Alternative Inputs for Door Positions**:  
  - Could `resolve_door_positions` accept `wall_solids` or `room_boundaries` instead of `wall_network`?  
  - **Uncertain**: Trajectories only validate `wall_network` pathway.  

- **Optional Calibration Steps**:  
  - If starting stock includes pre-calibrated fragments (`east_metric`, `west_metric`), `calibrate_east_sheet`/`calibrate_west_sheet` may be skipped.  
  - **Note**: This is untested but plausible.  

- **Direct Floor Slab Construction**:  
  - Could `floor_slabs` be generated without `trace_rooms` (e.g., from `wall_solids`)?  
  - **Uncertain**: Evidence only supports `trace_rooms` pathway.  

- **Tool Redundancy**:  
  - Are `split_intersections` or `extract_wall_axes` strictly required for `wall_network`?  
  - **Uncertain**: Trajectories assume `wall_network` is pre-existing in starting stock.  

---

## Notes
- This skill applies to workflows requiring `complete_model` or `floor_slabs` deliverables.  
- Conflicts between rules (e.g., `wall_network` vs. `wall_solids`) are resolved by inventory dependencies.  
- A single trajectory cannot establish universal rules; exceptions may exist.  
- Always verify inventory completeness before `publish`.  
```