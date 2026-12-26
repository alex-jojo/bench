---
name: dependency-fp06-r13
description: |
  Ensure door positions are resolved before publication by reusing the wall preparation sequence
---

### Provisional Skill: **Resolving Door Positions as a Precondition for Publication via Wall Preparation**

#### **Supported Rules**  
1. **Dependency Rule**: The output `door_positions` (required for publication) is produced by the `resolve_door_positions` tool, which is now encapsulated in `wall-preparation-sequence`.  
   - **Applicability**: This skill must be executed *after* `build_wall_footprints` and *before* `publish`.  
   - **Evidence**: Trajectory R13 failed due to missing `door_positions`, confirmed by the necessity of `resolve_door_positions` in the sequence.  

2. **Ordering Rule**: `wall-preparation-sequence` must precede `publish` but follows `build_wall_footprints`.  
   - **Applicability**: Valid only when `assembled_plan` and `metric_mosaic` are available.  
   - **Evidence**: Trajectory R13 executed `extrude_walls` but skipped the sequence, violating this order.  

#### **Key Observations**  
- **Critical Missing Step**: `resolve_door_positions` is now handled by `wall-preparation-sequence`, eliminating redundancy.  
- **Inventory Constraints**: The starting stock includes `assembled_plan` and `metric_mosaic`, satisfying prerequisites for the sequence.  

#### **Workflow**  
1. [reuse skill: wall-preparation-sequence | when: wall_axes and split_axes are available | provides: walls_with_openings, door_positions]  
2. **Publish**: Execute `publish` to export the deliverable after confirming `door_positions` is in the inventory.  

#### **Verification**  
Confirm the presence of `walls_with_openings` and `door_positions` in the inventory before calling `publish`.  

#### **Constraints / Guardrails**  
- Must execute `wall-preparation-sequence` in full before `publish`.  
- Requires `assembled_plan` and `metric_mosaic` as prerequisites.  
- Cannot repeat processing after completion due to single-use rules.  

#### **Output**  
- `walls_with_openings`  
- `door_positions`  
- Published deliverable (via `publish`)
