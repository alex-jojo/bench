---
name: dependency-fp06-r06
description: |
  Provisional Skill: Resolve Door Positions After Wall Extrusion
---

### Provisional Skill: Resolve Door Positions After Wall Extrusion

**Supported Rule**:  
To deliver door positions in model coordinates, the `resolve_door_positions` tool must be executed **after** generating `wall_solids` via `extrude_walls`. This ensures door positions are computed relative to fully extruded wall geometry. The wall axis network construction is a prerequisite for ensuring valid wall topology.

**Applicability**:  
- Observed in trajectory **R06**: The team extruded walls (`extrude_walls`) but **omitted** `resolve_door_positions`, leading to a failed publication. The required output `door_positions` was never generated.  
- The `resolve_door_positions` tool is the **only** producer of `door_positions` (per tool definitions), making it a necessary step for task success.

**Unresolved Cases**:  
- No evidence confirms whether `resolve_door_positions` depends on other intermediate steps (e.g., `wall_network` or `wall_axes`). Alternative paths (e.g., using `wall_footprints` instead of `wall_solids`) remain untested.  
- The failure in R06 does not rule out scenarios where `resolve_door_positions` might fail independently of prior steps (e.g., invalid input geometry).

**Key Observations**:  
- Trajectory R06’s publication failed because `door_positions` was missing from `available_outputs` despite completing `extrude_walls`.  
- The `inspect` tool could have validated inventory before submission but was not used.  

**Actionable Insight**:  
Always execute `resolve_door_positions` immediately after `extrude_walls` to ensure `door_positions` is available for publication. Reorder steps if necessary to prioritize this dependency.

## Workflow
1. [reuse skill: wall-axis-network-construction | when: wall network needed | provides: connected wall network]
2. extrude_walls
3. resolve_door_positions
