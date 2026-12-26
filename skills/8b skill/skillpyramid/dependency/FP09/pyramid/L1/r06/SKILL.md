---
name: dependency-fp09-r06
description: |
  Build floor slabs after calibrating fragments and constructing a wall network.
---

### Dependency-FP09-R06: Floor Slab Construction

## Purpose
Generate floor slabs as the final deliverable after completing wall network calibration and construction.

## When to Use
After successfully calibrating fragments, stitching sheets, and constructing a wall network. Required for publication.

## Inputs / Expected Context
- `east_metric` and `west_metric` from fragment calibration
- `assembled_plan` from sheet registration
- `wall_network` from intersection processing
- Available work units for construction

## Workflow
1. [reuse skill: wall-network-calibration-and-construction | when: fragments are calibrated and sheets are stitched | provides: wall network]
2. Execute `build_floor_slabs` to generate the required deliverable

## Verification
Confirm presence of `floor_slabs` in inventory after execution.

## Constraints / Guardrails
- Requires complete wall network as prerequisite
- Cannot be applied to non-calibrated fragments
- Work units must be available for construction

## Output
`floor_slabs` for final publication
