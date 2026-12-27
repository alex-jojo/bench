---
name: dependency-fp12-r13
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The trajectory confirms that the sequence of steps `build_wall_footprints → extrude_walls → [reuse skill: resolve-door-positions | when: wall_axes, room_boundaries, wall_network available | provides: door_positions] → cut_openings` produces the required output `walls_with_openings` (step 4), which is then published (step 5). The process_score reaches 1.0, indicating all required operations were completed successfully, and the final publication was accepted (`task_success`: true).  

**Observed Conditions:**  
- **Confirmed:** `walls_with_openings` is generated via `cut_openings` after prior steps (extrude_walls, resolve_door_positions, build_wall_footprints).  
- **Inventory:** All intermediate outputs (e.g., `wall_solids`, `door_positions`, `wall_network`) are available, enabling the final step.  
- **Resources:** Work units and calls decrease predictably with each step, aligning with single-use processing rules.  

**Tested vs. Untested Possibilities:**  
- **Ruled Out:** Alternative paths (e.g., skipping `build_wall_footprints` or using `calibrate_east_sheet`) are invalid because the required output `walls_with_openings` is only produced by `cut_openings`, and prior steps (like `extrude_walls`) are necessary for its input.  
- **Untested:** Could `split_intersections` or `stitch_sheets` contribute to `walls_with_openings`? The trajectory does not explore these, but the required output is explicitly achieved via `cut_openings`, making such alternatives unnecessary for this case.  

**Alternative Explanations:**  
- The success of `cut_openings` might depend on prior calibration (e.g., `calibrate_mosaic`), but the trajectory does not include such steps, leaving this as an unverified assumption.  
- The final publication could theoretically fail if `walls_with_openings` were missing, but the trajectory confirms its presence, ensuring acceptance.  

**Key Rule:**  
The required output `walls_with_openings` is only produced by `cut_openings`, which depends on prior steps (`extrude_walls`, `resolve_door_positions`, `build_wall_footprints`). This sequence is both necessary and sufficient for the deliverable.

# dependency-fp12-r13

## Purpose
Generate walls with openings by resolving door positions based on wall axes, room boundaries, and wall networks.

## When to Use
When wall axes, room boundaries, and wall networks are available to determine door positions for cutting openings.

## Inputs / Expected Context
- `wall_axes` from `extract_wall_axes`
- `room_boundaries` from `trace_rooms`
- `wall_network` from `weld_endpoints`

## Workflow
1. Use `build_wall_footprints` to establish foundation.
2. Generate full-height wall solids with `extrude_walls`.
3. [reuse skill: resolve-door-positions | when: wall_axes, room_boundaries, wall_network available | provides: door_positions]
4. Cut scheduled openings in walls using `cut_openings` to produce `walls_with_openings`.
5. Publish final output when all required artifacts are confirmed.

## Verification
- Confirm `walls_with_openings` are generated and accepted in the confirmed inventory.
- Ensure `door_positions` align with wall solids and metric mosaic in model coordinates.

## Constraints / Guardrails
- Requires wall axes, room boundaries, and wall networks to be available.
- Cannot skip this step if `door_positions` are needed for subsequent operations like `cut_openings`.
- Single-use processing: Repeating this tool after it has been executed voids the candidate.

## Output
`walls_with_openings` produced by cutting scheduled openings in walls, using resolved door positions for accurate placement.
