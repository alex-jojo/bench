---
name: dependency-fp10-r13
description: |
  Skill: Resolve Door Positions for Target Output (with reuse)
---

### Skill: Resolve Door Positions for Target Output (with reuse)

**Supported Rule**:  
To deliver *door_positions* (the required output for this task), the `wall-network-and-door-position-preparation` workflow **must be executed**. This atomic skill encapsulates the prerequisite sequence of wall-network construction and door-position resolution.  

**Applicability**:  
- Observed in trajectory **R13**: The task failed because `resolve_door_positions` was never called. The final attempt to `publish` was rejected, confirming that *door_positions* was missing from the inventory.  
- The `wall-network-and-door-position-preparation` workflow now explicitly guarantees *door_positions* as output, resolving the prior dependency gap.  

**Action**:  
In future tasks, invoke `wall-network-and-door-position-preparation` **before** attempting to publish, ensuring all prerequisites (e.g., `assembled_plan`, `wall_axes`) are present in the inventory.  

## Workflow
1. [reuse skill: wall-network-and-door-position-preparation | when: resolving door positions | provides: door_positions]

## Verification
Confirm that *door_positions* is present in the confirmed inventory after executing the reused workflow.

## Constraints / Guardrails
- Requires `assembled_plan` and `wall_axes` as prerequisites (managed by the reused workflow).
- Workflow sequence must not be interrupted or reordered.
