---
name: dependency-fp03-r10
description: |
  **Provisional Skill:**
---

The work order failed to produce `floor_slabs` because the `build_floor_slabs` tool was never executed, despite completing earlier steps like `stitch_sheets`, `extract_wall_axes`, and `weld_endpoints`. The required output `floor_slabs` is strictly tied to `build_floor_slabs`, which was omitted, leaving the deliverable unmet.  

# Resolve Floor Slabs Dependency

## Purpose
Ensure the `build_floor_slabs` tool is executed to generate the required `floor_slabs` output, even if intermediate steps are completed.

## When to Use
When `stitch_sheets`, `extract_wall_axes`, and `weld_endpoints` have been successfully executed, but `floor_slabs` remains unproduced.

## Inputs / Expected Context
- stitched_plan: Assembled plan from `stitch_sheets`
- wall_axes: Extracted wall axes from `extract_wall_axes`
- wall_network: Unified wall structure from `weld_endpoints`

## Workflow
1. Verify `stitch_sheets`, `extract_wall_axes`, and `weld_endpoints` have been completed
2. [reuse skill: resolve-door-positions | when: wall_axes and split_axes available | provides: door_positions]
3. Execute `build_floor_slabs` to generate `floor_slabs` from the assembled plan
4. Confirm `floor_slabs` is produced and confirmed in the inventory

## Verification
Check that `floor_slabs` is produced and confirmed in the inventory after executing `build_floor_slabs`.

## Constraints / Guardrails
- Requires `stitch_sheets`, `extract_wall_axes`, and `weld_endpoints` to be completed
- `build_floor_slabs` must be called explicitly; no alternative pathways exist
- Cannot skip `build_floor_slabs` even if intermediate steps are successful

## Output
floor_slabs: Completed floor slabs generated from the assembled plan
