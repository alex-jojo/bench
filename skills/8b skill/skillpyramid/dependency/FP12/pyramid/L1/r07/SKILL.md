---
name: dependency-fp12-r07
description: |
  Skill: Resolve Door Positions via Reused `resolve-door-positions` for Wall Modifications
---

### Skill: Resolve Door Positions via Reused `resolve-door-positions` for Wall Modifications
- **Supported Rule**: To deliver `door_positions`, the `resolve-door-positions` tool must be applied after wall axes or solids are established (e.g., `wall_axes`, `wall_solids`, or `split_axes`). This step is critical for locating openings in model coordinates.
- **Applicability**: Required when the target output is `door_positions` and the inventory lacks this artifact. The trajectory rules out omitting this step, as evidenced by the failed publication in `R07` (no `door_positions` in final inventory).
- **Unresolved Case**: If `wall_solids` or `wall_axes` are absent, alternative tools (e.g., `cut_openings`) might be needed first. However, in this instance, the inventory included `split_axes` and `wall_network`, which are prerequisites for `resolve-door-positions`.

### Workflow
1. [reuse skill: resolve-door-positions | when: wall_network and split_axes available | provides: door_positions]  
2. Confirm `door_positions` appears in `available_outputs` after execution.

### Inputs / Expected Context  
- `wall_network` (from `weld_endpoints` or `split_intersections`)  
- `split_axes` (from `split_intersections`)  
- `room_boundaries` (from `trace_rooms`)  

### Verification  
Confirm `door_positions` appears in `available_outputs` after execution.  

### Constraints / Guardrails  
- Requires valid wall network geometry; fails if inputs are incomplete.  
- Single-use tool; cannot be repeated without voiding the workflow.  
- Depends on external skill `resolve-door-positions` for door position calculation.  

### Output  
`door_positions` for scheduled door openings.
