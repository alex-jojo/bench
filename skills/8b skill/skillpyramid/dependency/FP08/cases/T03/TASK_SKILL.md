# Floor Slab Construction from Wall Network

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for all enclosed rooms using an existing wall network and room boundaries, following a validated sequential processing framework.

## Possible Strategies
1. **Verify Wall Network Completeness**: Confirm `wall_network` is available from starting stock.
2. **Trace Room Boundaries**: Use `trace_rooms` to generate `room_boundaries` from the wall network.
3. **Build Floor Slabs**: Execute `build_floor_slabs` using room boundaries to create slabs for all enclosed spaces.

## Retrieved Lessons
- **Dependency-fp08-r12**: `trace_rooms` must precede `build_floor_slabs` to define slab boundaries.
- **Complete-model-assembly-chain**: Sequential execution ensures structural integrity; skipping steps risks invalidating the candidate.
- **Dependency-fp08-r08**: `build_floor_slabs` is explicitly required; its absence causes publication failure.

## Execution Checklist
- **Confirm Inventory**: Ensure `wall_network` is present (starting stock includes this).
- **Trace Rooms**: Execute `trace_rooms` to produce `room_boundaries` (required for slab construction).
- **Build Slabs**: Run `build_floor_slabs` after room boundaries are defined.
- **Verify Completion**: Check `floor_slabs` is in `available_outputs` before using `publish`.

## Cautions
- **Missing Boundaries**: If `room_boundaries` are absent, `build_floor_slabs` will fail. Ensure `trace_rooms` completes successfully.
- **Resource Limits**: Monitor remaining work units (12 available) and calls (14 remaining). `build_floor_slabs` costs 1 work unit.
- **Order Sensitivity**: Do not omit `trace_rooms` before `build_floor_slabs`; this violates the validated dependency chain.

Current observations and environment feedback always override this skill.