---
name: dependency-fp03-r12
description: |
  Generate floor slabs from room boundaries using shared calibration-stitching workflow
---

# Room Floor Slab Generation from Traced Boundaries

## Purpose
Produce room floor slabs (`floor_slabs`) by reusing the standardized `calibrate-stitch-process-axes-trace-build` workflow to derive room boundaries.

## When to Use
When starting stock includes `wall_axes` and `assembled_plan` from prior processing, and no calibration or extrusion steps are needed.

## Inputs / Expected Context
- `wall_axes` (from prior extraction)
- `assembled_plan` (already stitched fragments)
- No need for pre-calibration or wall extrusion

## Workflow
[reuse skill: calibrate-stitch-process-axes-trace-build | when: wall_axes + assembled_plan | provides: floor_slabs + room_boundaries]

## Verification
Confirm `floor_slabs` is in inventory before submitting via **publish**

## Constraints / Guardrails
- Requires `wall_axes` and `assembled_plan` to be already available
- Cannot be used if wall_solids or door_positions are required
- Assumes room boundaries are implicitly derived through the reused workflow

## Output
- `floor_slabs` (room floor geometry)
