---
name: dependency-fp02-r18
description: |
  Provisional Skill: Wall Opening Fabrication Sequence with Reuse
---

# Wall Opening Fabrication Sequence with Reuse

## Purpose
Generate walls_with_openings by reusing the shared subskill for wall-opening fabrication, while maintaining task-specific dependencies on wall_network and wall_axes.

## When to Use
When wall_network and wall_axes are available (via build_wall_footprints) and the task requires producing walls_with_openings for deliverables.

## Inputs / Expected Context
- `wall_network` (from starting_stock, required for build_wall_footprints)
- `wall_axes` (from starting_stock, required for build_wall_footprints)

## Workflow
1. Execute `build_wall_footprints` using `wall_network` and `wall_axes` to generate `wall_footprints`.
2. [reuse skill: generate-walls-with-openings | when: wall_footprints available | provides: walls_with_openings]
3. Execute `publish` to deliver `walls_with_openings` as the final artifact.

## Verification
Confirm `walls_with_openings` is in the inventory before calling `publish`.

## Constraints / Guardrails
- Assumes `wall_network` and `wall_axes` are valid inputs for `build_wall_footprints`.
- Does not handle generation of `wall_solids` or `door_positions`—delegates to `generate-walls-with-openings`.
- Alternative paths (e.g., using `assembled_plan` directly) remain untested.

## Output
`walls_with_openings` (wall solids with scheduled openings, generated via reused subskill).
