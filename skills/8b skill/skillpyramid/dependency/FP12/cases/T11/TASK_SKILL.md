# Floor Slab Construction Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for all enclosed rooms using an existing assembled plan.

## Possible Strategies
1. Confirm the presence of `assembled_plan` from starting stock
2. Directly execute `build_floor_slabs` using the assembled plan's room boundaries
3. Verify `floor_slabs` output meets delivery requirements

## Retrieved Lessons
- **Critical Dependency**: `build_floor_slabs` must be executed after `assembled_plan` is confirmed (from dependency-fp12-r08)
- **Publication Requirement**: `floor_slabs` is a mandatory precondition for publication (dependency-fp12-r04)
- **Plan Utilization**: The existing `assembled_plan` contains necessary room boundaries, eliminating need for `trace_rooms` (dependency-fp12-r03)

## Execution Checklist
- Confirm `assembled_plan` is in available_outputs (inspect)
- Execute `build_floor_slabs` to generate required output
- Verify `floor_slabs` is present in inventory
- Use `publish` when all requirements are met

## Cautions
- Do not use `build_wall_footprints` instead of `build_floor_slabs` (dependency-fp12-r08)
- Ensure `assembled_plan` is the correct input format
- Avoid redundant operations that could consume work units
- Verify `floor_slabs` matches deliverable specifications before submission

Current observations and environment feedback always override this skill.