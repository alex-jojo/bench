---
name: dependency-fp08-r13
description: |
  Provisional Skill: Wall and Floor Assembly Workflow
---

### Provisional Skill: Wall and Floor Assembly Workflow

**Supported Rule**:  
To deliver a complete floor-plan model with rooms and door openings, **weld_endpoints → extrude_walls → trace_rooms → build_floor_slabs → resolve_door_positions → cut_openings** is a valid processing sequence. This workflow produces `floor_slabs` and `walls_with_openings`, satisfying the required `complete_model` output.  

**Applicability**:  
- **Confirmed** by trajectory R13, where this sequence was executed successfully with no irreversible failures.  
- **Inputs** must include `wall_axes` (from starting_stock) and `split_axes` (from starting_stock or prior processing).  
- **Dependencies**: `weld_endpoints` requires `wall_axes`; `extrude_walls` requires `wall_footprints` (built in step 2).  

**Unresolved Cases**:  
- **Untested alternatives**: Could `trace_rooms` be skipped if `room_boundaries` are not explicitly required? (Not ruled out here.)  
- **Missing validation**: No evidence confirms whether `metric_mosaic` or `assembled_plan` are strictly necessary for success.  

**Observations from R13**:  
- All steps consumed 1 work unit each, aligning with resource constraints.  
- Final submission via `publish` succeeded only after `walls_with_openings` and `floor_slabs` were in inventory.  

**Note**: A single trajectory cannot confirm this is the *only* valid sequence, but it establishes a working pattern for this instance.
