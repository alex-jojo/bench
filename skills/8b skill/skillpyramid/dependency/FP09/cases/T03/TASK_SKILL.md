# Floor Slab Construction from Wall Network

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for all enclosed rooms using an existing wall network as the foundational geometry.

## Possible Strategies
1. Confirm the wall network is fully formed from starting_stock
2. Execute direct floor slab construction using `build_floor_slabs`
3. Validate output before final submission

## Retrieved Lessons
- **wall-network-calibration-and-construction**: Wall network is foundational for spatial analysis
- **dependency-fp09-r06**: Direct linkage between wall network and floor slab construction
- **dependency-fp09-r18**: Sequential workflow validation for floor slab creation

## Execution Checklist
- [ ] **Inspect inventory** to confirm `wall_network` is available (starting_stock includes this)
- [ ] **Execute `build_floor_slabs`** to generate `floor_slabs` from wall network geometry
- [ ] **Verify inventory** contains `floor_slabs` before final submission
- [ ] **Use `publish`** to export deliverable when all requirements met

## Cautions
- Requires fully formed `wall_network` as prerequisite
- Cannot proceed without confirmed wall network availability
- Work units (12 available) sufficient for single `build_floor_slabs` operation
- Ensure no prior `floor_slabs` exist in inventory (starting_stock does not contain this)

Current observations and environment feedback always override this skill.