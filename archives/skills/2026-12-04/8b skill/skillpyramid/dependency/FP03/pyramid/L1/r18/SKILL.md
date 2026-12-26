---
name: dependency-fp03-r18
description: |
  Provisional Skill: Completing a Floor-Plan Model with Door Openings
---

### Provisional Skill: Completing a Floor-Plan Model with Door Openings

**Supported Rules:**  
1. **Sequential Processing:** To achieve the target deliverable (`complete_model`), the following steps must be executed in order:  
   - [reuse skill: trace-rooms | when: wall_network available | provides: room_boundaries]  
   - **Build floor slabs** (`build_floor_slabs`) to create `floor_slabs`.  
   - **Construct wall footprints** (`build_wall_footprints`) to generate `wall_footprints`.  
   - **Extrude walls** (`extrude_walls`) to produce `wall_solids`.  
   - **Resolve door positions** (`resolve_door_positions`) to obtain `door_positions`.  
   - **Cut openings** (`cut_openings`) to finalize `walls_with_openings`.  
   - **Publish** (`publish`) once all artifacts are confirmed.  

2. **Dependency on Starting Stock:** The trajectory assumes pre-existing outputs like `assembled_plan`, `wall_network`, and any required calibration artifacts from the starting stock.  

**Applicability:**  
This sequence is valid for cases where the starting stock includes `assembled_plan` and `wall_network`, and where door openings are defined via `door_positions` derived from resolved positions.  

**Unresolved Cases:**  
- **Alternative Calibration Paths:** The absence of `calibrate_east_sheet`/`calibrate_west_sheet` in the trajectory does not confirm whether calibration is always unnecessary. It may depend on whether `assembled_plan` already incorporates metric alignment.  
- **Tool Redundancy:** The use of `split_intersections` or `extract_wall_axes` is not tested here, though their outputs (`split_axes`, `wall_axes`) are present in the starting stock.  

**Observations:**  
- **Trajectory R18** confirms the validity of the sequence, with all steps completing without failure.  
- **Evidence Rules Out:** Repeating steps (e.g., rebuilding `floor_slabs`) or omitting `cut_openings` would void the candidate, as seen in the irreversible failure semantics.  
- **Single Example Limitation:** This trajectory does not establish a universal rule; other instances might require calibration or additional steps.  

**Citation:**  
- Trajectory `R18` (FP03) demonstrates the sequence’s success under the given conditions.  
- The starting stock’s pre-existing outputs (`assembled_plan`, `wall_network`, etc.) justify omitting tools like `stitch_sheets`.
