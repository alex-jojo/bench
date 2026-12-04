---
name: dependency-fp04-r12
description: |
  Provisional Skill: Floor-Plan Assembly Workflow
---

### Provisional Skill: Floor-Plan Assembly Workflow

**Supported Rules:**  
- **Sequential Dependency:** `build_wall_footprints` → `extrude_walls` → `trace_rooms` → `build_floor_slabs` → `resolve_door_positions` → `cut_openings` → `publish`  
  *Observations (R12):* Each step in this sequence was executed in order, with outputs (`wall_footprints`, `wall_solids`, `room_boundaries`, etc.) incrementally added to the inventory. The workflow succeeded only after all intermediate artifacts were confirmed.  

- **Reuse of Starting Stock:** Pre-existing `assembled_plan`, `split_axes`, and `wall_network` were reused without reprocessing.  
  *Observations (R12):* Starting stock included these items, and no tools were repeated, adhering to the "single-use" constraint.  

- **Submission Condition:** `publish` requires `floor_slabs` and `walls_with_openings` in inventory.  
  *Observations (R12):* Final `publish` succeeded after `build_floor_slabs` and `cut_openings` completed, confirming these as required deliverables.  

**Applicability:**  
- This sequence applies to floor-plan models requiring room boundaries, slabs, and openings.  
- Independent steps (e.g., `calibrate_east_sheet`, `stitch_sheets`) may be reordered if not part of the core workflow.  

**Unresolved Cases:**  
- *Untested Possibility:* Could `trace_rooms` be deferred until after `cut_openings`? (Evidence does not rule this out.)  
- *Evidence-Ruled Out:* Repeating `extrude_walls` or `build_wall_footprints` would void the candidate (per R12’s irreversible failure policy).  

**Alternative Explanations:**  
- The order of `resolve_door_positions` and `cut_openings` might vary if door data is precomputed.  
- `metric_mosaic` and `split_axes` were unused in R12 but may be required for other deliverables.  

**Cited Trajectory:** R12 (task_success: true).
