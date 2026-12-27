---
name: dependency-fp03-r18
description: |
  **Provisional Skill:** The sequence of processing steps—`build_floor_slabs`, `build_wall_footprints`, `extrude_walls`, `resolve_door_positions`, `cut_openings`, and `publish`—was executed successfully in the trajectory **R18**, resulting in the acceptance of the final deliverable (`complete_model`). The observations confirm that each operation was completed without failure, and the final `publish` action was accepted, indicating all required artifacts (`floor_slabs`, `wall_solids`, `walls_with_openings`, `door_positions`, etc.) were in the confirmed inventory.
---

# Resolve Door Positions in Model Coordinates

## Purpose
Execute a standardized workflow to generate door positions by aligning wall axes with scheduled openings.

## When to Use
When wall axes and split intersection axes are available to define door placement in model coordinates.

## Inputs / Expected Context
- wall_axes: Extracted wall axes from the plan
- split_axes: Split intersection axes for precise alignment
- wall_solids: Wall structures for opening placement

## Workflow
1. Verify wall_axes and split_axes are available in the inventory
[reuse skill: resolve-door-positions | when: wall_axes and split_axes available | provides: door_positions]
2. Generate door_positions output for subsequent processing
3. Use door_positions to cut openings in wall_solids
4. Publish the complete model with updated wall structures

## Verification
Check that door_positions is produced and confirmed in the inventory after execution.

## Constraints / Guardrails
- Requires wall_axes and split_axes to be available
- Single-use tool; cannot be repeated with missing inputs
- Cannot be used without valid wall_solids context

## Output
door_positions: Scheduled door openings aligned with wall structures in model coordinates
