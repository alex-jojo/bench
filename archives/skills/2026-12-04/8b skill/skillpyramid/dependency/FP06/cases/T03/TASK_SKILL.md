# Build Floor Slabs for Enclosed Rooms

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `floor_slabs` for all enclosed rooms using existing wall network and assembled plan data, ensuring all required outputs are fulfilled before final submission.

## Possible Strategies
1. Verify `floor_slabs` are not already in inventory
2. Execute `build_floor_slabs` operation using available `wall_network` and `assembled_plan`
3. Confirm `floor_slabs` production success
4. Finalize with deliverable submission

## Retrieved Lessons
- **Prerequisite Validation**: Ensure `wall_network` and `assembled_plan` are present before initiating construction (from `dependency-fp06-r01` and `dependency-fp06-r17`).
- **Direct Construction**: Leverage existing wall network data to generate floor slabs without requiring intermediate room boundary tracing (from `dependency-fp06-r16`).
- **Final Submission**: Use `publish` only when `floor_slabs` are confirmed in inventory (from `dependency-fp06-r17`).

## Execution Checklist
1. **Inspect Inventory**: Use `inspect` to verify `floor_slabs` are not already present in inventory.
2. **Build Floor Slabs**: If `floor_slabs` are missing, execute `build_floor_slabs` to generate them using existing `wall_network` and `assembled_plan`.
3. **Confirm Success**: Verify `floor_slabs` are now in inventory through `inspect`.
4. **Publish Deliverable**: Use `publish` to submit the completed `floor_slabs` when all requirements are met.

## Cautions
- **Prerequisite Check**: Fail if `wall_network` or `assembled_plan` are missing from inventory before initiating `build_floor_slabs`.
- **No Redundant Operations**: Avoid repeating `build_floor_slabs` if `floor_slabs` are already present.
- **Submission Dependency**: Only use `publish` when `floor_slabs` are confirmed in inventory; incomplete artifacts will void the order.

Current observations and environment feedback always override this skill.