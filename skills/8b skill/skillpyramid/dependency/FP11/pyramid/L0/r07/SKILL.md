---
name: dependency-fp11-r07
description: |
  Skill: **Floor Slab Construction Dependency**
---

### Skill: **Floor Slab Construction Dependency**

**Supported Rule:**  
To satisfy the target deliverable "floor_slabs," the `build_floor_slabs` tool must be executed **after** all prerequisite operations that establish room boundaries and wall solids. This step is critical for generating the required output and cannot be inferred from earlier steps.

**Applicability:**  
This rule applies when the `floor_slabs` output is explicitly required (as in this instance) and the trajectory lacks this step. The evidence confirms that the final publication was rejected due to missing `floor_slabs`, even though other steps (e.g., `stitch_sheets`, `extract_wall_axes`) were completed.

**Unresolved Cases:**  
- **Untested Possibility:** Could `floor_slabs` be derived indirectly from other outputs (e.g., `wall_solids` or `room_boundaries`)? The tools list explicitly ties `floor_slabs` to `build_floor_slabs`, ruling out alternative derivations.  
- **Evidence-Ruled Out:** The trajectory’s rejection of publication confirms `floor_slabs` was absent, invalidating any assumption that it could be generated without explicitly calling `build_floor_slabs`.

**Citation:**  
Trajectory `R07` (FP11) shows the final `publish` step failed due to missing `floor_slabs`, despite completing 3/4 required operations. This validates that `build_floor_slabs` is a mandatory step absent in the sequence.  

**Alternative Explanations:**  
- The `floor_slabs` requirement might depend on additional unlisted tools or outputs not observed in this instance.  
- The order of operations (e.g., `build_floor_slabs` before or after `trace_rooms`) could vary without affecting the necessity of the step.
