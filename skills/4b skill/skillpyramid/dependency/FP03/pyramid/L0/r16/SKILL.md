---
name: dependency-fp03-r16
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The trajectory establishes that the sequence of operations `build_wall_footprints`, `extrude_walls`, `resolve_door_positions`, and `cut_openings` reliably produces `walls_with_openings` when starting with `assembled_plan`, `split_axes`, `wall_axes`, and `wall_network`. This aligns with the rule that **processing steps must follow a logical order** to avoid voiding candidates (e.g., `cut_openings` requires `wall_solids` from `extrude_walls`).  

**Supported Rules:**  
1. **Single-use processing**: Repeating completed steps (e.g., `extrude_walls` after `wall_solids` is already in inventory) voids the candidate.  
2. **Required output dependency**: `cut_openings` is only valid when `wall_solids` and `door_positions` are available (confirmed in the trajectory).  
3. **Publication trigger**: `publish` is valid only when all artifacts (including `walls_with_openings`) are in the confirmed inventory.  

**Untested Possibility**:  
Could `split_intersections` or `weld_endpoints` be used earlier to refine `wall_axes` before `extrude_walls`? The trajectory skips these, but their omission does not violate rules since `wall_network` (from starting stock) already ensures connectivity.  

**Evidence-Ruled-Out Case**:  
Using `calibrate_mosaic` or `stitch_sheets` is invalid here, as the target is `walls_with_openings`, not an assembled drawing or calibrated mosaic. The trajectory’s success depends on avoiding such tools.  

**Alternative Explanation**:  
The success of `cut_openings` relies on `door_positions` (from `resolve_door_positions`) and `wall_solids` (from `extrude_walls`), but no tool in the trajectory explicitly verifies these inputs. This leaves open the possibility that `door_positions` could have been derived from `split_axes` instead of `wall_network`, though the current workflow is valid.
