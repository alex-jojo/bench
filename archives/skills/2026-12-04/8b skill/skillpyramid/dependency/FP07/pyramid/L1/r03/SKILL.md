---
name: dependency-fp07-r03
description: |
  Resolve door positions using a pre-prepared wall network and room boundaries
---

### Provisional Skill: Door Position Resolution with Wall Network Preparation  
**Supported Rules**:  
1. **Reuse Requirement**: Execute the wall network preparation sequence via reuse:  
   [reuse skill: wall-network-preparation | when: assembled_plan and wall_axes are available | provides: wall_network, room_boundaries]  
   This ensures wall geometry and room boundaries are defined before door positions can be localized.  

2. **Prerequisite Inventory**: The starting stock (`assembled_plan`, `east_metric`, `source_sheets`, `west_metric`) must be present to initiate the chain.  

**Unresolved Cases**:  
- **Alternative Paths**: Could `resolve_door_positions` be executed without `trace_rooms` in other instances? The evidence does not rule this out, as this trajectory only demonstrates one valid pathway.  
- **Tool Redundancy**: Could `split_intersections` or `weld_endpoints` be omitted if `wall_network` is pre-existing? The trajectory assumes these steps are necessary here, but their absence in other cases remains untested.  

**Observations**:  
- Trajectory **R03** successfully completes the task by adhering to the sequence above, confirming the chain’s validity for this instance.  
- No irreversible failures occurred, and the final `door_positions` output was accepted via `publish`.  

**Caveat**: This skill applies to the specific conditions of the recorded instance (e.g., starting stock, tool availability). Generalization requires further validation.

# Wall Network Preparation

## Purpose
Resolve door positions by leveraging a pre-prepared wall network and room boundaries.

## When to Use
After wall network and room boundaries are established as prerequisites for door localization.

## Inputs / Expected Context
- `assembled_plan` (from stitching fragmented sheets)
- `wall_axes` (extracted from the plan)
- `split_axes` (from splitting intersections)
- `wall_network` (from welding endpoints)

## Workflow
1. [reuse skill: wall-network-preparation | when: assembled_plan and wall_axes are available | provides: wall_network, room_boundaries]  
2. Apply `resolve_door_positions` to localize door openings within the defined wall network.

## Verification
Confirm the presence of `wall_network`, `room_boundaries`, and `door_positions` in the inventory after execution.

## Constraints / Guardrails
- Must be executed in the specified order; skipping any step voids the network.
- Requires `assembled_plan` and `wall_axes` as foundational inputs.
- Cannot be used independently of downstream tasks requiring room boundaries.

## Output
- `door_positions` (localized door openings)
