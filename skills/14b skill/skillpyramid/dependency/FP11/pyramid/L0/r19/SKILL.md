---
name: dependency-fp11-r19
description: |
  Provisional Skill: Floor-Plan Model Assembly
---

### Provisional Skill: Floor-Plan Model Assembly

**Supported Rules**  
- **Wall Network Dependency**: To prepare for publication, the wall network (`wall_network`) must be generated via the sequence:  
  `stitch_sheets` → `extract_wall_axes` → `split_intersections` → `weld_endpoints`.  
  This chain was completed in trajectory **R19** (steps 2–5), producing `wall_network` as a prerequisite for room boundary tracing (`trace_rooms`).  

- **Publication Requirements**: The deliverable `complete_model` requires both **floor slabs** (`floor_slabs`) and **walls with openings** (`walls_with_openings`). In **R19**, the attempt to `publish` failed because `floor_slabs` and `walls_with_openings` were never generated (observed in step 7: `available_outputs` lacked these).  

**Applicability**  
- The wall-processing chain (steps 2–5) is valid for preparing room boundaries but **insufficient** for final publication.  
- **Untested Possibility**: `build_floor_slabs` and `cut_openings` (tools not used in R19) may be required to fulfill `complete_model`.  
- **Evidence-Ruled-Out Case**: The trajectory confirms that `publish` cannot succeed without `floor_slabs` and `walls_with_openings`, as these are explicitly required by the target deliverable.  

**Alternative Explanations**  
- If `floor_slabs` and `walls_with_openings` are derived from earlier steps (e.g., `room_boundaries`), this dependency is unproven. However, the tool definitions imply these outputs must be explicitly generated.  

**Cited Observations**  
- **R19.step7**: `available_outputs` did not include `floor_slabs` or `walls_with_openings` at submission.  
- **Tool Definitions**: `build_floor_slabs` and `cut_openings` are required to produce outputs explicitly named in the `required_output` (`complete_model`).  

This skill emphasizes the necessity of completing both wall-network and floor/door-processing chains for publication, while preserving uncertainty about indirect dependencies.
