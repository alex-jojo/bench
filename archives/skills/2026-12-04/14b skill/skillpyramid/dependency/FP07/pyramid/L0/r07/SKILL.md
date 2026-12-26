---
name: dependency-fp07-r07
description: |
  Provisional Skill: Resolve Door Positions Before Publication
---

### Provisional Skill: Resolve Door Positions Before Publication

**Supported Rules:**  
- To deliver `door_positions`, the `resolve_door_positions` tool must be executed. This step is required for publication, as evidenced by the failed attempt in trajectory **R07** where `door_positions` were absent from `available_outputs` during the final `publish` call.  
- The `resolve_door_positions` tool likely depends on prior steps like `stitch_sheets` (to assemble the plan) and `split_intersections` (to process axes), as these were completed before the failed publication.  

**Applicability:**  
- This rule applies to tasks requiring `door_positions` in model coordinates. The trajectory confirms that omitting `resolve_door_positions` blocks publication, even if other steps (e.g., `split_intersections`) are complete.  

**Unresolved Cases:**  
- The exact input dependencies for `resolve_door_positions` are not fully tested. While `assembled_plan` and `split_axes` were available in trajectory **R07**, it is unclear if these alone suffice to trigger `resolve_door_positions` or if additional steps (e.g., `trace_rooms`) are required. Alternative explanations include the possibility of missing inputs or incorrect ordering.  

**Observations from R07:**  
- `resolve_door_positions` was never invoked, leading to the absence of `door_positions` in `available_outputs`.  
- The `publish` tool rejected the submission due to incomplete inventory, confirming that `door_positions` are mandatory for the deliverable.
