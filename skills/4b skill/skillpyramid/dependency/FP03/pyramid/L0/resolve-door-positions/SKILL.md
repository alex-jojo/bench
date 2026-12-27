---
name: resolve-door-positions
description: |
  Align scheduled door openings with wall axes in model coordinates.
---

# Resolve Door Positions

## Purpose
Locate door openings within wall structures using predefined axes and intersection data.

## When to Use
When wall axes and split intersection axes are available to define door placement in model coordinates.

## Inputs / Expected Context
- wall_axes: Extracted wall axes from the plan
- split_axes: Split intersection axes for precise alignment
- wall_solids: Wall structures for opening placement

## Workflow
1. Verify wall_axes and split_axes are available in the inventory
2. Apply resolve_door_positions tool to calculate door positions
3. Generate door_positions output for subsequent processing

## Verification
Check that door_positions is produced and confirmed in the inventory after execution.

## Constraints / Guardrails
- Requires wall_axes and split_axes to be available
- Single-use tool; cannot be repeated with missing inputs
- Cannot be used without valid wall_solids context

## Output
door_positions: Scheduled door openings aligned with wall structures in model coordinates
