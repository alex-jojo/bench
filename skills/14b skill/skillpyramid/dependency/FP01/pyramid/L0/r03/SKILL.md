---
name: dependency-fp01-r03
description: |
  Provisional Skill: Build Floor Slabs Before Final Publication
---

### Provisional Skill: Build Floor Slabs Before Final Publication

**Observations:**  
In trajectory **R03**, the steps `weld_endpoints`, `build_wall_footprints`, `extrude_walls`, `resolve_door_positions`, and `cut_openings` were executed successfully, producing `walls_with_openings` and other intermediate outputs. However, the final `publish` step failed, indicating the deliverable `complete_model` was incomplete. The starting_stock did **not** include `floor_slabs`, and no action was taken to generate them. The required output `complete_model` likely demands both **floor slabs** and **walls with openings**.

**Supported Rule:**  
The deliverable `complete_model` requires **both** floor slabs and walls with scheduled openings. The absence of `floor_slabs` in the final inventory (confirmed by the rejected `publish` step) rules out the possibility that floor slabs were already present or unnecessary. Thus, **`build_floor_slabs` must be executed** before submission to satisfy the task.

**Untested Possibility vs. Evidence-Ruled-Out Cases:**  
- **Untested:** Whether `floor_slabs` could be derived from `assembled_plan` or other starting_stock items (e.g., `source_sheets`).  
- **Ruled Out:** The assumption that walls alone suffice for `complete_model` (since the task failed despite walls_with_openings being present).  

**Applicability:**  
This rule applies when the target deliverable explicitly requires floor slabs (as in this instance). If future tasks omit this requirement, `build_floor_slabs` may be unnecessary.  

**Unresolved Cases:**  
- Whether `floor_slabs` could be generated via an alternative path (e.g., from `room_boundaries` or `wall_footprints`).  
- Whether the failure to publish was due to other missing artifacts (e.g., calibration metrics).  

**Cited Trajectory:** R03 (failed publication due to missing `floor_slabs`).
