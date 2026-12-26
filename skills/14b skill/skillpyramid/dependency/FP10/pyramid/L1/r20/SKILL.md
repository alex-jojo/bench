---
name: dependency-fp10-r20
description: |
  Provisional Skill: Floor-Plan Model Assembly with Reused Wall Network Preparation
---

### Provisional Skill: Floor-Plan Model Assembly with Reused Wall Network Preparation

**Supported Rule:**  
When starting_stock includes `assembled_plan`, `room_boundaries`, `split_axes`, and `wall_axes`, the required steps to deliver `complete_model` are:  
1. [reuse skill: wall-network-and-door-position-preparation | when: generating room boundaries, door positions, or wall geometries | provides: wall_network, door_positions]  
2. **Build floor slabs** (requires `room_boundaries` from starting_stock).  
3. **Construct wall footprints** (requires `wall_network` from reused workflow).  
4. **Extrude walls** (requires `wall_footprints` from step 3 and `split_axes` from starting_stock).  
5. **Cut openings** (requires `wall_solids` from step 4 and `door_positions` from reused workflow).  
6. **Publish** only when `floor_slabs`, `walls_with_openings`, and all starting_stock artifacts are confirmed in inventory.  

**Applicability:**  
This sequence succeeded in trajectory **R20** with a `task_success` outcome. The steps align with dependencies:  
- `build_floor_slabs` and `build_wall_footprints` reuse starting_stock prerequisites.  
- `extrude_walls` depends on `wall_footprints` (produced in step 3) and `split_axes` (from starting_stock).  
- `cut_openings` requires `wall_solids` (produced in step 4) and `door_positions` (from reused workflow).  

**Unresolved Cases:**  
- No evidence confirms whether reordering steps (e.g., `extrude_walls` before `build_wall_footprints`) would fail or succeed.  
- The role of `metric_mosaic` and `source_sheets` in starting_stock remains untested; they may be redundant or required for alternate validation paths.  

**Observations from R20:**  
- `publish` was valid only after all required outputs (`floor_slabs`, `walls_with_openings`) were in inventory.  
- Repeating prior steps (e.g., re-running `build_floor_slabs`) would void the candidate, as confirmed by the irreversible failure rule.  

**Alternative Explanations Preserved:**  
- The success might depend on unobserved interactions between `assembled_plan` and `metric_mosaic` in starting_stock.  
- `split_axes` and `wall_axes` in starting_stock may have been preprocessed by prior, unrecorded operations.
