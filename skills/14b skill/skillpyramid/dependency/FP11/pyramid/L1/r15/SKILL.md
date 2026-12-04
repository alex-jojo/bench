---
name: dependency-fp11-r15
description: |
  Provisional Skill: Door Position Calibration Workflow
---

### Provisional Skill: Door Position Calibration Workflow

**Supported Rules:**
- **resolve_door_positions** is required to generate `door_positions` for the target deliverable. The failed publication in trajectory **R15** confirms that `door_positions` was absent from the inventory when `publish` was called, indicating this step was omitted.
- **generate-room-boundaries** is now a shared reusable operation that encapsulates `split_intersections`, `weld_endpoints`, and `trace_rooms`. Its execution in R15 did not prevent publication failure, suggesting it is independent of the door-position calibration path.

**Applicability:**
- This rule applies when the target deliverable explicitly requires `door_positions`. The evidence from R15 establishes that **resolve_door_positions** must be executed to fulfill this requirement. No other steps in the trajectory (e.g., `extrude_walls`, `cut_openings`) were tested in this instance, so their role in enabling `resolve_door_positions` remains unconfirmed.

**Unresolved Cases:**
- **Untested possibility:** Whether `resolve_door_positions` depends on `wall_solids` (produced by `extrude_walls`) or other unexecuted tools. The trajectory does not confirm if `wall_solids` or `cut_openings` are prerequisites for `resolve_door_positions`.
- **Evidence rules out:** The assumption that `door_positions` can be generated without explicitly calling `resolve_door_positions`. The failed publication in R15 directly demonstrates this, as no other tool produces `door_positions`.

**Alternative Explanations Preserved:**
- The `wall_axes` in starting_stock might suffice for `resolve_door_positions` without requiring `wall_solids` or `extrude_walls`. This remains untested in the provided trajectory.

## Workflow
1. [reuse skill: generate-room-boundaries | when: room boundary analysis required | provides: room_boundaries]
2. Execute `resolve_door_positions` to generate `door_positions` for the deliverable

## Verification
Confirm `door_positions` exists in inventory after execution

## Constraints / Guardrails
- Requires valid `assembled_plan` and `wall_axes` in starting_stock
- Fails if `resolve_door_positions` is not explicitly called
- Cannot proceed without confirmed `room_boundaries` output from generate-room-boundaries
