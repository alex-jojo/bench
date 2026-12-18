# Floor Slab Construction from Wall Network

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for all enclosed rooms using an existing wall network as the foundational structure.

## Possible Strategies
1. Verify the availability of the wall network from starting stock
2. Execute the `build_floor_slabs` operation directly using the wall network
3. Confirm the generated floor slabs meet delivery requirements

## Retrieved Lessons
- **wall-network-dependency-workflow**: Wall network serves as prerequisite for room-based operations
- **dependency-fp09-r11**: Floor slabs require room boundaries, which are derived from wall network structure
- **dependency-fp09-r16**: Final publication requires floor slabs to be present in inventory

## Execution Checklist
- [ ] **Confirm wall_network availability** in starting stock (required input for room boundary inference)
- [ ] **Execute `build_floor_slabs`** operation (single-use, consumes 1 work unit)
- [ ] **Verify floor_slabs** is produced and matches required output specifications
- [ ] **Use `publish`** when floor_slabs is confirmed in inventory (zero work unit cost)

## Cautions
- Requires fully formed wall_network; cannot proceed without this input
- Single-use operation: Repeating `build_floor_slabs` after successful execution voids the candidate
- Failure at any step permanently ends the work order
- Ensure wall_network is properly formed before execution (split_intersections and weld_endpoints must have completed in prior steps)

Current observations and environment feedback always override this skill.