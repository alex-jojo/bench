---
name: dependency-fp07-r07
description: |
  Skill: Door Position Resolution Dependency with Wall Network Preparation
---

# Door Position Resolution Dependency with Wall Network Preparation

## Purpose
Resolve door positions by leveraging a pre-prepared wall network and assembled plan, ensuring proper alignment with structural elements.

## When to Use
After assembling fragmented sheets and preparing wall networks, when door positions are required as prerequisites for further processing.

## Inputs / Expected Context
- `assembled_plan` (from stitching fragmented sheets)
- `wall_axes` (extracted from the plan)
- `split_axes` (from splitting intersections)
- `wall_network` (from welding endpoints)

## Workflow
1. **Prepare Wall Network**: [reuse skill: wall-network-preparation | when: split_intersections | provides: wall_network]  
   - This step handles splitting intersections, welding endpoints, building wall footprints, and tracing rooms.
2. **Stitch Sheets**: Execute `stitch_sheets` to register the two drawing fragments in a common frame, producing `assembled_plan`.
3. **Resolve Door Positions**: Run `resolve_door_positions` to locate each scheduled opening in model coordinates, producing `door_positions`.

## Verification
Confirm the presence of `assembled_plan`, `wall_network`, and `door_positions` in the inventory after execution.

## Constraints / Guardrails
- Must be executed in the specified order; skipping any step voids the network or door positions.
- Requires `assembled_plan` and `wall_axes` as foundational inputs.
- Cannot be used independently of downstream tasks requiring door positions.

## Output
- `door_positions` (defined door locations)
