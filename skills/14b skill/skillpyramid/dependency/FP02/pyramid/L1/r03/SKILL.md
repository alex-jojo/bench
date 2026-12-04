---
name: dependency-fp02-r03
description: |
  Provisional Skill: **Delegate Wall-Opening Fabrication to Shared Sequence**
---

### Provisional Skill: **Delegate Wall-Opening Fabrication to Shared Sequence**

**Supported Rules:**  
- To produce `walls_with_openings`, delegate to the atomic sequence `extrude-walls-cut-openings-sequence`, which internally handles wall solid generation, door position resolution, and opening cuts.  
- This skill applies when the required output is `walls_with_openings` and the inventory includes `wall_network` and `door_positions`.  

**Unresolved Cases:**  
- The evidence does not confirm whether `extrude-walls-cut-openings-sequence` depends on prior steps like `weld_endpoints` or `split_intersections`.  
- No observation confirms whether `cut_openings` requires additional inputs beyond what the sequence handles.  

**Cited Trajectory:**  
- **R03**: Submission failed due to missing `walls_with_openings`, despite having `door_positions` and `wall_network`.  

**Alternative Explanations Preserved:**  
- Untested: Could `extrude-walls-cut-openings-sequence` be skipped if `walls_with_openings` are already present in `starting_stock`?  
- Evidence rules out: The sequence cannot produce `walls_with_openings` without `wall_network` and `door_positions`.  

## Workflow
1. [reuse skill: extrude-walls-cut-openings-sequence | when: wall_network and door_positions available | provides: walls_with_openings]

## Verification
Confirm `walls_with_openings` is in the inventory after executing the sequence.

## Constraints / Guardrails
- Cannot be applied if `wall_network` or `door_positions` are missing
- Requires sufficient work units to execute the sequence
- Cannot reuse prior `walls_with_openings` (single-use constraint)

## Inputs / Expected Context
- `wall_network` (from weld_endpoints or similar operations)
- `door_positions` (from resolve_door_positions or similar operations)
