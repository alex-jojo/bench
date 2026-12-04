# Resolve Door Position Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `door_positions` artifact from an `assembled_plan` by directly applying coordinate resolution, leveraging pre-existing metric calibration and plan assembly.

## Possible Strategies
Directly execute `resolve_door_positions` on the pre-assembled plan, bypassing unnecessary wall construction steps since only door position data is required.

## Retrieved Lessons
- dependency-fp02-r01: Confirms `resolve_door_positions` produces model coordinates when wall_network is available
- dependency-fp02-r18: Highlights work unit constraints and output verification requirements
- dependency-fp02-r04: Emphasizes inventory verification before submission

## Execution Checklist
1. [Inspect] Confirm `assembled_plan` is in starting_stock
2. [Execute] Run `resolve_door_positions` to generate `door_positions` (consumes 1 work unit)
3. [Verify] Confirm `door_positions` appears in available_outputs
4. [Submit] Use `publish` tool to deliver the required output

## Cautions
- Do not attempt wall construction operations (extrude_walls, cut_openings) as they are irrelevant to this task
- Ensure `resolve_door_positions` is only called once (single-use constraint)
- Verify `door_positions` is the sole required output before submission
- Respect work unit limits (12 available, 1 needed for processing)

Current observations and environment feedback always override this skill.