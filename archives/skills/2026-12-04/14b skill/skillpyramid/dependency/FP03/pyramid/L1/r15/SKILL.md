---
name: dependency-fp03-r15
description: |
  Provisional Skill for Instance FP03 with shared workflow reuse
---

# Provisional Skill for Instance FP03

## Purpose
Provide door position resolution workflow requiring wall_solids and walls_with_openings, building on shared calibration and room boundary generation

## When to Use
When starting with wall_axes, assembled_plan, and source_sheets but needing door_positions for submission, after completing shared calibration and room boundary generation

## Inputs / Expected Context
- Wall axes (wall_axes) from shared workflow
- Assembled plan (assembled_plan) from shared workflow
- Source sheets (source_sheets) for calibration
- Starting_stock containing west_metric/east_metric calibration data

## Workflow
[reuse skill: calibrate-stitch-process-axes-trace-build | when: uncalibrated fragments + wall_axes | provides: floor_slabs + room_boundaries]
1. Generate wall_solids via extrude_walls (requires wall_footprints)
2. Cut openings via cut_openings (requires wall_solids)
3. Resolve door positions via resolve_door_positions (requires walls_with_openings)
4. Submit using publish once door_positions is confirmed

## Verification
Confirm presence of door_positions in inventory before final submission

## Constraints / Guardrails
- Requires shared workflow completion before execution
- Cannot be used if wall_solids or door_positions are already pre-generated
- Must follow shared workflow's output constraints

## Output
- door_positions (model coordinates of openings)
- Published deliverable with complete inventory validation
