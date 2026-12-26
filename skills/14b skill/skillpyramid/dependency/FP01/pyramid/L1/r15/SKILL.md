---
name: dependency-fp01-r15
description: |
  Floor Slab Construction Dependency with Plan Preparation Reuse
---

# Floor Slab Construction Dependency

## Purpose
Generate floor slabs for enclosed rooms by reusing the plan preparation workflow to ensure room boundaries are defined before slab generation.

## When to Use
When delivering `floor_slabs` requires executing the shared plan preparation workflow (calibration, stitching, axis processing, welding, room tracing) as a prerequisite.

## Inputs / Expected Context
- Starting stock with uncalibrated drawing fragments (source_sheets)
- No prior wall network or room boundaries

## Workflow
1. [reuse skill: plan-preparation-workflow | when: plan calibration needed | provides: assembled_plan, split_axes, wall_network, room_boundaries]
2. Execute `build_floor_slabs` tool using `room_boundaries` from the plan preparation workflow

## Verification
Confirm presence of:
- `floor_slabs` (output of build_floor_slabs)
- All plan preparation outputs (assembled_plan, split_axes, wall_network, room_boundaries)

## Constraints / Guardrails
- Must execute plan preparation workflow before running `build_floor_slabs`
- Fails if plan preparation workflow produces invalid room boundaries
- Cannot bypass plan preparation even if starting_stock contains partial outputs

## Output
Floor slabs (`floor_slabs`) generated for enclosed rooms defined in the prepared plan
