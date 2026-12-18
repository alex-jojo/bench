---
name: resolve-door-positions
description: |
  Resolves door positions using wall network data to enable accurate opening scheduling.
---

### Skill: Door Position Resolution

**Purpose**  
Determine the precise coordinates for door openings based on wall network geometry.

**When to Use**  
After wall axes are split and welded into a coherent network, and room boundaries are traced.

**Inputs / Expected Context**  
- `wall_network` (from `weld_endpoints` or `split_intersections`)  
- `room_boundaries` (from `trace_rooms`)  
- `split_axes` (from `split_intersections`)  

**Workflow**  
1. Validate wall network completeness via `weld_endpoints` and `split_intersections`.  
2. [reuse skill: resolve-door-positions | when: wall network is validated | provides: door positions in model coordinates]  
3. Output `door_positions` as required input for `cut_openings` and `walls_with_openings`.  

**Verification**  
Confirm `door_positions` appears in `available_outputs` after execution.  

**Constraints / Guardrails**  
- Requires valid wall network geometry; fails if inputs are incomplete.  
- Single-use tool; cannot be repeated without voiding the workflow.  

**Output**  
`door_positions` for scheduled door openings.
