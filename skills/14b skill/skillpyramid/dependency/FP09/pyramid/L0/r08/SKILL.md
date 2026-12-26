---
name: dependency-fp09-r08
description: |
  Provisional Skill: Assemble Floor-Plan Model with Door Openings
---

### Provisional Skill: Assemble Floor-Plan Model with Door Openings

**Supported Rules:**
- **Stitching fragments** (`stitch_sheets`) is required to assemble the base plan from `east_metric` and `west_metric` fragments.
- **Extracting and splitting wall axes** (`extract_wall_axes`, `split_intersections`) and **welding endpoints** (`weld_endpoints`) are necessary to form a coherent wall network (`wall_network`).
- **Resolving door positions** (`resolve_door_positions`) must precede wall extrusion to align openings with the model.
- **Tracing rooms** (`trace_rooms`) and **building floor slabs** (`build_floor_slabs`) are required for the structural components of the deliverable.

**Applicability:**
- The trajectory establishes that `assembled_plan`, `wall_network`, `door_positions`, and `floor_slabs` are intermediate steps toward the `complete_model`. However, **publication failed** because `walls_with_openings` (produced by `cut_openings`) and `wall_footprints` (produced by `build_wall_footprints`) were never generated. These are likely required for the `complete_model` deliverable.

**Unresolved Cases:**
- **Untested possibility:** The trajectory does not confirm whether `extrude_walls` (to create `wall_solids`) and `cut_openings` (to produce `walls_with_openings`) are required. The failure to publish may stem from missing these steps.
- **Evidence rules out:** The current inventory after step 7 lacks `walls_with_openings` and `wall_footprints`, which are likely prerequisites for publication. Reusing `door_positions` alone (from step 5) is insufficient without corresponding wall geometry.

**Trajectory Context:**
- **ID:** R08 (task_success: false)
- **Observations:** `floor_slabs` and `door_positions` were produced, but `walls_with_openings` and `wall_footprints` were absent. The submission tool (`publish`) was invoked prematurely. 

**Alternative Explanations:**
- The `complete_model` might require `wall_footprints` (not `walls_with_openings`) if openings are inferred from `room_boundaries` rather than explicit cutting. However, this contradicts the tool `cut_openings`'s purpose.
