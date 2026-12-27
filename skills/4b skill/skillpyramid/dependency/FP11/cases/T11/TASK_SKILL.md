# Build Floor Slabs for Enclosed Rooms

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for every enclosed room using the assembled plan as the foundational input.

## Possible Strategies
1. **Confirm Assembled Plan**: Verify that `assembled_plan` is available in the inventory (starting stock).
2. **Trigger Floor Slab Construction**: Execute `build_floor_slabs` to produce the required output.
3. **Validate Output**: Ensure `floor_slabs` are confirmed in the inventory before finalizing the deliverable.

## Retrieved Lessons
- **build_floor_slabs**: Directly produces `floor_slabs` when executed with the assembled plan as input.
- **assembled_plan**: A critical starting stock item that serves as the basis for floor slab construction.
- **Single-use Constraint**: `build_floor_slabs` can only be executed once and cannot be repeated.

## Execution Checklist
1. **Confirm Assembled Plan**: Check that `assembled_plan` is in the confirmed inventory. If missing, no further action is possible.
2. **Execute build_floor_slabs**: Call the tool to generate floor slabs for all enclosed rooms.
3. **Verify Output**: Ensure `floor_slabs` are present in the inventory and that `release_candidates` ≥ 1.
4. **Publish**: Use the `publish` tool only when all required artifacts (`floor_slabs`) are confirmed in the inventory.

## Cautions
- **Single-use Processing**: Do not repeat `build_floor_slabs` as it is single-use and voids the candidate if attempted again.
- **Resource Check**: Ensure `work_units` are sufficient (≥ 1) before executing `build_floor_slabs`.
- **Inventory Dependency**: If `assembled_plan` is missing, the entire workflow is invalid and cannot proceed.
- **Publication Trigger**: `publish` is only allowed when all required outputs (`floor_slabs`) are confirmed in the inventory.

Current observations and environment feedback always override this skill.