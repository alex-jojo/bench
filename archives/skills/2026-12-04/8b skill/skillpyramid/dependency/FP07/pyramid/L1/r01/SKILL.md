---
name: dependency-fp07-r01
description: |
  Construct floor slabs by assembling fragmented sheets, extracting wall axes, and reusing a shared wall network preparation sequence.
---

# Dependency-FP07-R01: Floor Slab Construction

## Purpose
Produce floor slabs by first assembling fragmented sheets into a cohesive plan, extracting wall axes, and then leveraging a shared wall network preparation sequence to build wall footprints and trace room boundaries.

## When to Use
When fragmented source sheets require stitching, wall axes need extraction, and floor slabs must be constructed from room boundaries.

## Inputs / Expected Context
- `source_sheets` (fragmented plan drawings)
- `assembled_plan` (from stitching fragmented sheets)
- `wall_axes` (extracted from the plan)

## Workflow
1. **Stitch Sheets**: Use `stitch_sheets` to combine fragmented source sheets into an `assembled_plan`.
2. **Extract Wall Axes**: Apply `extract_wall_axes` to the `assembled_plan` to generate `wall_axes`.
3. [reuse skill: wall-network-preparation | when: wall_axes | provides: wall_network and room_boundaries]
4. **Build Floor Slabs**: Execute `build_floor_slabs` using the `room_boundaries` produced by the shared sequence.

## Verification
Confirm the presence of `assembled_plan`, `wall_axes`, `wall_network`, `room_boundaries`, and `floor_slabs` in the inventory after execution.

## Constraints / Guardrails
- Requires `source_sheets` to be fragmented and unaligned.
- Cannot omit `stitch_sheets` or `extract_wall_axes` without breaking the shared sequence.
- The shared sequence must complete successfully for `build_floor_slabs` to proceed.

## Output
- `floor_slabs` (constructed using room boundaries)
