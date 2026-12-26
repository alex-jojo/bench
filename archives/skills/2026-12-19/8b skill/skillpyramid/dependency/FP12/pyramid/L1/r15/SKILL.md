---
name: dependency-fp12-r15
description: |
  Provisional Skill: Floor Slab Construction Sequence with Door Position Resolution
---

### Provisional Skill: Floor Slab Construction Sequence with Door Position Resolution

**Purpose**  
Deliver floor slabs for enclosed rooms by establishing wall networks, tracing room boundaries, and resolving door positions before slab creation.

**When to Use**  
After wall axes are split and welded into a coherent network, and room boundaries are traced. Requires `resolve-door-positions` to determine door placements for accurate wall modification workflows.

**Inputs / Expected Context**  
- `assembled_plan`  
- `metric_mosaic`  
- `source_sheets`  
- `split_axes`  
- `wall_axes`  
- `wall_network` (from `weld_endpoints`)  
- `room_boundaries` (from `trace_rooms`)  

**Workflow**  
1. Execute `weld_endpoints` to create a unified wall network from split axes.  
2. Run `trace_rooms` to identify room boundaries from the wall network.  
3. [reuse skill: resolve-door-positions | when: wall_network and room_boundaries are available | provides: door_positions] to calculate precise door openings in model coordinates.  
4. Use `build_floor_slabs` to generate floor slabs using room boundaries and the resolved door positions.  

**Verification**  
Confirm `door_positions` appears in `available_outputs` after `resolve-door-positions` execution, and `floor_slabs` is produced by `build_floor_slabs`.  

**Constraints / Guardrails**  
- Requires valid wall network geometry and room boundaries; fails if inputs are incomplete.  
- Single-use tool; cannot repeat `weld_endpoints`, `trace_rooms`, or `resolve-door-positions` without voiding the workflow.  
- `resolve-door-positions` must precede `build_floor_slabs` to ensure door openings are accounted for in slab creation.  

**Output**  
`floor_slabs` with integrated door positioning data for accurate room enclosures.
