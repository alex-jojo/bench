---
name: dependency-fp03-r07
description: |
  Skill: **Build Floor Slabs for Enclosed Rooms**
---

### Skill: **Build Floor Slabs for Enclosed Rooms**

**Supported Rule**:  
To deliver floor slabs for enclosed rooms, the `build_floor_slabs` operation must be executed **after** the room boundaries are defined via the `trace-rooms-for-room-boundaries` skill. This is inferred from the failure in trajectory **R07**, where the agent attempted to publish without having generated `floor_slabs`, despite completing `extract_wall_axes` and `stitch_sheets`.

**Applicability**:  
- **Required Dependency**: `build_floor_slabs` depends on `room_boundaries`, which are produced by the reusable `trace-rooms-for-room-boundaries` skill. The trajectory shows `trace_rooms` was not executed, leaving room boundaries undefined.  
- **Observations**: In R07, the agent skipped `trace_rooms` and `build_floor_slabs`, instead proceeding to `publish` with incomplete inventory. The system rejected publication because `floor_slabs` were missing.  

**Unresolved Cases**:  
- The trajectory does not confirm whether `trace_rooms` is strictly required for `build_floor_slabs` (alternative: `wall_network` or `wall_solids` might suffice).  
- No evidence rules out using `floor_slabs` directly from `assembled_plan` without explicit `build_floor_slabs` processing.  

**Actionable Insight**:  
For future tasks, prioritize executing `trace-rooms-for-room-boundaries` → `build_floor_slabs` to ensure `floor_slabs` are present before publishing. Reuse `assembled_plan` (from `stitch_sheets`) as input where applicable.

## Workflow
1. [reuse skill: trace-rooms-for-room-boundaries | when: wall_network available | provides: room_boundaries]
2. Execute `build_floor_slabs` using the generated `room_boundaries` to produce `floor_slabs`.

## Verification
Confirm `floor_slabs` is present in the inventory after execution.

## Constraints / Guardrails
- Repeating `trace-rooms-for-room-boundaries` on the same `wall_network` voids the candidate.
- Requires a valid `wall_network` input for the reused skill; invalid geometry may produce incomplete or incorrect boundaries.

## Output
`floor_slabs` artifact required for publication.
