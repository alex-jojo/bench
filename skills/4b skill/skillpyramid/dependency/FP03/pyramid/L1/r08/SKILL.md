---
name: dependency-fp03-r08
description: |
  **Provisional Skill:**
---

The trajectory establishes that the required deliverable "complete_model" was not met, as the final publication was rejected. The observations confirm that the `walls_with_openings` output (necessary for door openings in walls) is missing, despite `door_positions` being generated. This indicates a missing processing step: **`cut_openings`** was not executed, which is critical for creating openings in wall solids.  

**Established Conditions:**  
- The `cut_openings` tool was not used, leaving `walls_with_openings` absent.  
- `door_positions` were successfully generated, but their integration into walls requires `cut_openings`.  
- The `assembled_plan` (from starting stock) and other outputs like `wall_network` and `floor_slabs` are present, but they do not fulfill the deliverable without wall openings.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested:** Whether `door_positions` could be applied to walls without explicitly cutting openings (e.g., via automated alignment).  
- **Ruled Out:** The hypothesis that `walls_with_openings` is redundant or already implied by `door_positions` is invalid, as the publication rejection confirms the need for explicit cutting of openings.  

**Alternative Explanation:**  
The rejection may also stem from incomplete integration of `room_boundaries` or `wall_axes`, but the missing `cut_openings` step directly invalidates the requirement for door openings in walls. The trajectory does not test whether `walls_with_openings` can be generated through alternative methods (e.g., modifying `wall_solids` directly).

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
4. Apply cut_openings to walls_solids to create walls_with_openings
5. Ensure door_positions are integrated into walls_with_openings for final publication

## Verification
Check that door_positions is produced and confirmed in the inventory after execution.

## Constraints / Guardrails
- Requires wall_axes and split_axes to be available
- Single-use tool; cannot be repeated with missing inputs
- Cannot be used without valid wall_solids context

## Output
door_positions: Scheduled door openings aligned with wall structures in model coordinates
