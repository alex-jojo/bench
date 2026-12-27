---
name: dependency-fp03-r13
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The trajectory establishes that calibrating fragments (east/west sheets) and stitching them into an assembled plan does not suffice to produce the required output `walls_with_openings`. The required output is explicitly tied to the `cut_openings` tool, which was not executed in this instance.  

# Resolve Door Positions in Assembled Plan

## Purpose
Ensure door openings are aligned with wall axes in the assembled plan after stitching fragments.

## When to Use
When wall axes and split intersection axes are available in the assembled plan context.

## Inputs / Expected Context
- wall_axes: Extracted wall axes from the plan
- split_axes: Split intersection axes for precise alignment
- assembled_plan: Stitched plan containing wall structures

## Workflow
1. Verify wall_axes and split_axes are available in the inventory
2. [reuse skill: resolve-door-positions | when: wall_axes and split_axes available | provides: door_positions]
3. Generate door_positions output for subsequent processing
4. Apply cut_openings to walls_with_openings using door_positions

## Verification
Check that door_positions is produced and confirmed in the inventory after step 2, and that walls_with_openings is generated in step 4.

## Constraints / Guardrails
- Requires wall_axes and split_axes to be available
- Single-use tool; cannot be repeated with missing inputs
- Cannot be used without valid assembled_plan context

## Output
door_positions: Scheduled door openings aligned with wall structures in model coordinates
walls_with_openings: Walls with door openings cut from wall_solids
