---
name: dependency-fp09-r09
description: |
  Construct a complete floor-plan model using a reusable wall-openings workflow
---

### Provisional Skill: Constructing a Complete Floor-Plan Model with Reused Wall Openings Workflow

**Supported Rules:**  
1. **Sequence Dependency:**  
   - To produce a `complete_model`, execute:  
     - **Trace rooms** (`trace_rooms`) to generate `room_boundaries`.  
     - **Build floor slabs** (`build_floor_slabs`) using `room_boundaries`.  
     - **Construct wall footprints** (`build_wall_footprints`) to enable wall extrusion.  
     - **[Reuse Wall Openings Workflow]**: Execute `wall-openings-workflow` to generate `walls_with_openings` from `wall_network` and pre-existing `door_positions`.  
     - **Publish** (`publish`) the final model once all artifacts (`floor_slabs`, `walls_with_openings`, etc.) are available.  

   **Applicability:**  
   This sequence leverages the canonical `wall-openings-workflow` (merged from r05/r14/r17) to handle wall extrusion, door positioning, and opening cuts. The workflow requires `wall_network` as input and produces `walls_with_openings` as output.  

2. **Pre-Existing Artifacts:**  
   - The `starting_stock` includes `assembled_plan`, `door_positions`, `split_axes`, `wall_axes`, `wall_network`, `east_metric`, and `west_metric`, which are reused without modification.  
   - `door_positions` (required for `cut_openings`) is already present in the initial inventory, eliminating the need to generate it.  

**Unresolved Cases:**  
- **Alternative Order:** Could `build_floor_slabs` and `build_wall_footprints` be reordered? The trajectory assumes wall footprints are built before extrusion, but the evidence does not rule out alternative dependencies (e.g., floor slabs might influence wall placement).  
- **Redundancy:** The presence of `split_axes` and `wall_network` in the initial stock suggests they may be used in unobserved steps (e.g., aligning walls or resolving intersections), but their role in the final model is not explicitly tested.  

**Tested Exclusions:**  
- The trajectory rules out skipping `trace_rooms` or the `wall-openings-workflow`, as their outputs (`room_boundaries`, `walls_with_openings`) are critical for the final model.  
- Repeating steps (e.g., recalibrating sheets) is invalid, as the tools are single-use.  

**Caveats:**  
This skill applies to cases where `door_positions` is pre-existing and `assembled_plan` is already calibrated. Variations (e.g., missing `door_positions`) would require additional steps not observed here.

[reuse skill: wall-openings-workflow | when: wall_network and door_positions are available | provides: walls_with_openings]
