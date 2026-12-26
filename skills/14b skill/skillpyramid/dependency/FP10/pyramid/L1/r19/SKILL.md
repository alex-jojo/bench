---
name: dependency-fp10-r19
description: |
  Floor-Plan Model Assembly with Reused Wall Network Preparation
---

# Floor-Plan Model Assembly with Reused Wall Network Preparation

## Purpose
Assemble a complete floor-plan model by leveraging a pre-prepared wall network and door positions, then constructing foundational elements and openings.

## When to Use
When assembling a floor-plan model that requires wall network preparation as a prerequisite, followed by floor slabs, wall footprints, and openings.

## Inputs / Expected Context
- `assembled_plan` (from starting_stock or `stitch_sheets`)
- `wall_axes` (from `extract_wall_axes` or starting_stock)
- `floor_slabs` (from `build_floor_slabs`)
- `wall_solids` (from `extrude_walls`)
- `walls_with_openings` (from `cut_openings`)

## Workflow
1. [reuse skill: wall-network-and-door-position-preparation | when: preparing wall network and door positions | provides: wall_network and door_positions]
2. **Build floor slabs** (`build_floor_slabs`) to establish the base geometry.
3. **Construct wall footprints** (`build_wall_footprints`) to define wall boundaries.
4. **Generate full-height wall solids** (`extrude_walls`) from footprints.
5. **Cut scheduled openings** (`cut_openings`) using resolved door positions.
6. **Publish the complete model** (`publish`) after verifying all required artifacts are in `available_outputs`.

## Verification
Confirm that `floor_slabs`, `walls_with_openings`, and `complete_model` are present in the confirmed inventory after execution.

## Constraints / Guardrails
- Reuse of `wall-network-and-door-position-preparation` must occur before `cut_openings`.
- Single-use operations; repeating steps voids the only candidate.
- Requires `assembled_plan` and `wall_axes` as prerequisites for the reused skill.

## Output
- `complete_model` (final assembled floor-plan model with slabs, walls, and openings)
