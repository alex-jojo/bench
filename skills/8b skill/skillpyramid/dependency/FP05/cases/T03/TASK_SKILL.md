# Floor Slab Construction with Wall Network Reuse

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for all enclosed rooms using an existing wall network, avoiding redundant wall processing.

## Possible Strategies
1. Leverage the pre-existing `wall_network` from starting stock to directly construct floor slabs
2. Execute `build_floor_slabs` operation with available wall network data
3. Validate output meets delivery requirements through inspection
4. Finalize with publication when all requirements are satisfied

## Retrieved Lessons
- **construct-wall-network**: Provides foundation for using wall network data
- **dependency-fp05-r07**: Demonstrates floor slab construction with network reuse
- **dependency-fp05-r02**: Establishes network-based slab construction dependency chain
- **dependency-fp05-r12**: Highlights sequential processing with network reuse

## Execution Checklist
- [ ] Confirm `wall_network` is present in starting stock (already available)
- [ ] Execute `build_floor_slabs` to generate `floor_slabs`
- [ ] Use `inspect` to verify `floor_slabs` is in inventory
- [ ] Call `publish` when `floor_slabs` is confirmed

## Cautions
- Assumes `wall_network` fully represents room boundaries
- Requires direct slab construction without additional room tracing
- Ensure `floor_slabs` is the only required output before publication
- Monitor work units (12 available) and remaining calls (14)

Current observations and environment feedback always override this skill.