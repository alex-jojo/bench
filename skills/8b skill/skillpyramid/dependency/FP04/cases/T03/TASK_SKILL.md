# Deliver Floor Slabs for Enclosed Rooms

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor_slabs for all enclosed rooms using existing wall_network data to bypass room boundary tracing.

## Possible Strategies
- Leverage pre-existing wall_network to directly construct floor slabs
- Execute build_floor_slabs as the sole required operation
- Validate output presence before submission

## Retrieved Lessons
- resolve-door-positions-cut-openings-workflow (demonstrates dependency management for sequential operations)

## Execution Checklist
- [ ] Confirm wall_network is in available_outputs (starting_stock includes this)
- [ ] Execute build_floor_slabs to produce floor_slabs
- [ ] Verify floor_slabs appears in available_outputs
- [ ] Use publish to submit deliverable when all requirements are met

## Cautions
- Assumes wall_network sufficiency for floor slab generation
- Requires exact match of wall_network in inventory
- No room boundary tracing needed due to complete wall network data
- Failure to confirm wall_network presence voids the candidate

Current observations and environment feedback always override this skill.