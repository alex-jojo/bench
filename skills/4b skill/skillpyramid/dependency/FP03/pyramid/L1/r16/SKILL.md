---
name: dependency-fp03-r16
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The trajectory confirms that `cut_openings` is the required operation to produce `walls_with_openings`, which is the deliverable. The steps `extrude_walls` (to generate `wall_solids`) and `resolve_door_positions` (to determine opening locations) are necessary prerequisites. The presence of `wall_axes` in the starting stock allows skipping `extract_wall_axes`, as it is already available.  

**Observations:**  
- **Tested Rule:** `cut_openings` on `wall_solids` (from `extrude_walls`) directly produces `walls_with_openings`, aligning with the target output.  
- **Untested Possibility:** `extract_wall_axes` could have been used to derive `wall_axes`, but its omission is justified because `wall_axes` was already in the starting stock.  
- **Alternative Explanation:** The absence of `extract_wall_axes` in the steps does not invalidate the outcome, as the required `wall_axes` were pre-existing.  

**Applicability:**  
- The sequence `extrude_walls → [reuse skill: resolve-door-positions | when: wall_axes and split_axes available | provides: door_positions] → cut_openings` is validated by the successful publication of `walls_with_openings`.  
- The evidence rules out the necessity of `extract_wall_axes` in this instance due to pre-existing `wall_axes`.  

**Unresolved Case:**  
Whether `resolve_door_positions` could be replaced by another method (e.g., direct measurement) remains untested, but the trajectory’s success confirms its validity.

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
2. [reuse skill: resolve-door-positions | when: wall_axes and split_axes available | provides: door_positions]
3. Generate door_positions output for subsequent processing

## Verification
Check that door_positions is produced and confirmed in the inventory after execution.

## Constraints / Guardrails
- Requires wall_axes and split_axes to be available
- Single-use tool; cannot be repeated with missing inputs
- Cannot be used without valid wall_solids context

## Output
door_positions: Scheduled door openings aligned with wall structures in model coordinates
