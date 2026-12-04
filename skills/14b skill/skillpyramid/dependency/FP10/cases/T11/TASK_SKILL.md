# Room Floor Slab Generation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `floor_slabs` for enclosed rooms using an `assembled_plan` as input, adhering to inventory constraints and processing dependencies.

## Possible Strategies
1. Confirm `assembled_plan` is available in starting_stock.
2. Use `trace_rooms` to generate `room_boundaries` if not already present.
3. Execute `build_floor_slabs` using `room_boundaries` as input.
4. Verify `floor_slabs` are in inventory before final submission.

## Retrieved Lessons
- Room boundaries (`room_boundaries`) are mandatory prerequisites for `build_floor_slabs` (confirmed in trajectories R03, R06, R11, R15).
- `assembled_plan` is a foundational input for room-based outputs (trajectory R14).
- Reusing existing `room_boundaries` avoids redundant processing (trajectory R19).
- `trace_rooms` must execute before `build_floor_slabs` to ensure room definitions are complete (trajectory R06).

## Execution Checklist
1. **Inspect inventory** to confirm `assembled_plan` is available (starting_stock).
2. **Check for `room_boundaries`** in available_outputs:
   - If absent, execute `trace_rooms` to generate them.
   - If present, skip this step.
3. **Execute `build_floor_slabs`** using `room_boundaries` as input.
4. **Verify `floor_slabs`** are in inventory via inspection.
5. **Use `publish`** only when `floor_slabs` are confirmed in inventory.

## Cautions
- Do not repeat `trace_rooms` if `room_boundaries` already exist in inventory.
- Avoid assuming dependencies like `wall_footprints` or `extrude_walls` are required unless explicitly needed.
- Repeating `build_floor_slabs` or using it without `room_boundaries` will void the candidate.
- Always confirm `floor_slabs` are in inventory before attempting to publish.

Current observations and environment feedback always override this skill.