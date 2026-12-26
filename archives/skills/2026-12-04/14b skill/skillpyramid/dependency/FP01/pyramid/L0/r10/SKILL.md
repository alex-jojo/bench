---
name: dependency-fp01-r10
description: |
  Provisional Skill: Floor-Plan Model Completion
---

### Provisional Skill: Floor-Plan Model Completion

**Supported Rules**  
1. **Sequence Dependency**: To deliver `complete_model`, the steps `extrude_walls` → `resolve_door_positions` → `cut_openings` → `trace_rooms` → `build_floor_slabs` → `publish` are effective when starting from the provided `starting_stock` (which includes `assembled_plan`, `wall_network`, and calibrated metrics).  
2. **Inventory Reuse**: Outputs in `starting_stock` (e.g., `wall_footprints`, `split_axes`) are reused implicitly, avoiding redundant processing.  
3. **Submission Condition**: `publish` succeeds only when all required artifacts (`floor_slabs`, `walls_with_openings`, `room_boundaries`) are confirmed in inventory.  

**Applicability**  
- This sequence applies to instances where the starting_stock includes pre-calibrated fragments (`assembled_plan`, `east_metric`, `west_metric`) and wall network data.  
- The order ensures dependencies (e.g., `cut_openings` requires `door_positions`, which depends on `resolve_door_positions`).  

**Unresolved Cases**  
- **Untested Possibilities**: Alternative sequences (e.g., `trace_rooms` before `cut_openings`) or methods (e.g., using `stitch_sheets` to regenerate `assembled_plan`) are not ruled out but untested here.  
- **Evidence-Ruled-Out**: Repeating steps (e.g., re-running `extrude_walls`) or submitting before `floor_slabs` and `walls_with_openings` are confirmed would void the candidate.  

**Observations**  
- Trajectory **R10** confirms that the sequence completes the target deliverable with 6 calls and 7 work units.  
- The `starting_stock` already included `wall_network` and `split_axes`, bypassing earlier steps like `weld_endpoints` or `extract_wall_axes`.  

**Alternative Explanations**  
- If `assembled_plan` were missing, `stitch_sheets` might be required before `calibrate_mosaic`.  
- `trace_rooms` might be optional if `room_boundaries` are already in `starting_stock`.  

---  
This skill is provisional and context-specific to the instance rules inferred from **R10**.
