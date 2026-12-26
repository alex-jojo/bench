---
name: dependency-fp11-r18
description: |
  Skill: Constructing a Complete Floor-Plan Model
---

### Skill: Constructing a Complete Floor-Plan Model  
**Supported Rules:**  
1. **Sequential Processing:** To achieve the `complete_model` deliverable, the following steps must be executed in this order:  
   - `build_floor_slabs` (to create floor slabs).  
   - `build_wall_footprints` (to establish wall footprints).  
   - `extrude_walls` (to generate full-height wall solids).  
   - `resolve_door_positions` (to locate openings in model coordinates).  
   - `cut_openings` (to apply scheduled openings to wall solids).  
   - `publish` (to finalize the deliverable when all artifacts are available).  

2. **Dependency Chain:** The `complete_model` requires intermediate outputs like `wall_solids`, `door_positions`, and `walls_with_openings`, which are produced by prior steps. These outputs must be present in the inventory before `publish` can succeed.  

**Applicability:**  
This sequence applies to instances where the starting stock includes `assembled_plan`, `room_boundaries`, `split_axes`, `wall_axes`, `wall_network`, and calibrated fragments (`east_metric`, `west_metric`). The order ensures walls and floors are constructed before openings are applied.  

**Unresolved Cases:**  
- **Alternative Sequencing:** Could `resolve_door_positions` or `cut_openings` be performed earlier if door data were available in starting stock? The evidence here rules out this possibility because the trajectory assumes door positions are derived from scheduled openings, not pre-existing data.  
- **Tool Redundancy:** The `stitch_sheets` or `calibrate_mosaic` tools are not used, suggesting that the `assembled_plan` and calibration outputs (`east_metric`, `west_metric`) were already sufficient for alignment.  

**Citations:**  
- Trajectory `R18` confirms that executing these steps in this order produces a valid `complete_model` (terminal `publication_accepted`).  
- The absence of failed steps or irreversible failures in the trajectory supports the irreversibility of the processing chain.  

**Note:** This skill is provisional and applies only to instances with identical starting stock and deliverable requirements. Alternative workflows may exist for different configurations.
