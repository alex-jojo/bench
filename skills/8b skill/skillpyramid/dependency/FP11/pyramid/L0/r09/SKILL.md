---
name: dependency-fp11-r09
description: |
  Provisional Skill: Floor-Plan Completion Workflow
---

### Provisional Skill: Floor-Plan Completion Workflow  
**Rules:**  
1. **Sequence Dependency:** Split intersections (`split_intersections`), weld endpoints (`weld_endpoints`), trace rooms (`trace_rooms`), build floor slabs (`build_floor_slabs`), and resolve door positions (`resolve_door_positions`) are required in this order to generate intermediate outputs (e.g., `split_axes`, `wall_network`, `room_boundaries`, `floor_slabs`, `door_positions`).  
2. **Publication Prerequisite:** The `publish` tool requires all outputs from the above steps **plus** `wall_solids` or `metric_mosaic` (untested in this case).  
3. **Failure Mitigation:** If `publish` is rejected, check for missing outputs like `wall_solids` (from `extrude_walls`) or `metric_mosaic` (from `calibrate_mosaic`), which are not explicitly confirmed in this trajectory.  

**Observations:**  
- The trajectory successfully completed steps 1–5, achieving a `process_score` of 0.55 (5/9) but failed to publish due to an unspecified rejection.  
- Starting stock included `assembled_plan`, `wall_axes`, and `source_sheets`, but no `wall_solids` or `metric_mosaic` (critical for complete_model).  
- The untested possibility of requiring `extrude_walls` or `calibrate_mosaic` is not ruled out, as the rejection could stem from missing artifacts.  

**Unresolved Cases:**  
- The exact reason for publication rejection remains ambiguous.  
- Whether `wall_solids` or `metric_mosaic` are mandatory for `complete_model` depends on external rules not explicitly stated in the trajectory.  

**Applicability:**  
This skill applies to instances where the target deliverable requires floor slabs, door openings, and wall networks, but may need additional steps (e.g., wall extrusion or calibration) to meet publication criteria.
