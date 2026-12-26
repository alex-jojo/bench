---
name: dependency-fp10-r09
description: |
  Provisional Skill for Floor-Plan Model Completion
---

# Provisional Skill for Floor-Plan Model Completion

## Purpose
Provide a provisional workflow for completing floor-plan models by building floor slabs, while addressing unmet prerequisites for publication.

## When to Use
When attempting to complete a floor-plan model (`complete_model`) and encountering publication failures due to missing wall-network preparation or door-position resolution.

## Inputs / Expected Context
- `assembled_plan` (from starting_stock or `stitch_sheets`)
- `wall_axes` (from `extract_wall_axes` or starting_stock)

## Workflow
1. [reuse skill: wall-network-and-door-position-preparation | when: wall-network and door-position prerequisites | provides: wall_network, door_positions]
2. Build floor slabs (`build_floor_slabs`) to generate the base structural layer.
3. Attempt to publish the model using the completed floor slabs and resolved wall-network dependencies.

## Verification
Confirm that `floor_slabs` are present and that `wall_network` and `door_positions` are available via the reused skill before invoking `publish`.

## Constraints / Guardrails
- Publication requires both `floor_slabs` and resolved wall-network/door-position dependencies.
- Reuse of `wall-network-and-door-position-preparation` must precede `publish` to avoid rejection.

## Output
- `floor_slabs` (base structural layer)
- `complete_model` (if all prerequisites are satisfied)
