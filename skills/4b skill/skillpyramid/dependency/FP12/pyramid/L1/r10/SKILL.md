---
name: dependency-fp12-r10
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The trajectory establishes that the required deliverable ("complete_model") is achieved by sequentially applying: `weld_endpoints`, `trace_rooms`, `build_floor_slabs`, `build_wall_footprints`, `extrude_walls`, and [reuse skill: resolve-door-positions | when: wall_axes, room_boundaries, wall_network available | provides: door_positions], followed by `cut_openings`, and `publish`. Each step’s output is reused in subsequent steps, ensuring dependencies are met. The final `publish` confirms all artifacts (floor_slabs, walls_with_openings, door_positions, etc.) are in the confirmed inventory.

**Established Conditions:**  
- All required operations are single-use and irreversible, with no repeated or missing inputs.  
- The starting stock (`assembled_plan`, `metric_mosaic`, etc.) is leveraged to enable downstream processing.  
- The final `publish` is accepted, validating that all artifacts for "complete_model" are present.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested:** Could `resolve_door_positions` be skipped if `cut_openings` implicitly handles door placements?  
- **Ruled Out:** The trajectory explicitly includes `resolve_door_positions` (producing `door_positions`), which is necessary for accurate door placement in `cut_openings`. Without it, the door openings would lack model coordinates, violating the target requirement.  

**Alternative Explanations:**  
- The order of `weld_endpoints` and `trace_rooms` could theoretically be swapped, but the trajectory’s success confirms their current sequence is valid.  
- The use of `split_axes` in the starting stock may enable `weld_endpoints`, but this is not directly tested in the trajectory.

## Purpose
A workflow to construct a complete architectural model by sequentially applying foundational operations and reusing critical door-positioning capabilities.

## When to Use
When assembling a complete architectural model requiring precise door placement, wall network resolution, and spatial coordination.

## Inputs / Expected Context
- `assembled_plan` (from `stitch_sheets`)
- `metric_mosaic` (from `calibrate_mosaic`)
- `wall_axes` (from `extract_wall_axes`)
- `split_axes` (from `split_intersections`)
- `wall_network` (from `weld_endpoints`)
- `room_boundaries` (from `trace_rooms`)

## Workflow
1. Apply `weld_endpoints` to create a unified wall network.
2. Use `trace_rooms` to define room boundaries.
3. Generate floor slabs with `build_floor_slabs`.
4. Construct wall footprints using `build_wall_footprints`.
5. Extrude walls into full-height solids with `extrude_walls`.
6. [reuse skill: resolve-door-positions | when: wall_axes, room_boundaries, wall_network available | provides: door_positions]
7. Cut scheduled openings in walls with `cut_openings`.
8. Publish the complete model.

## Verification
- Confirm `door_positions` is generated and accepted in the confirmed inventory.
- Validate all artifacts (floor_slabs, walls_with_openings, door_positions) are present before `publish`.

## Constraints / Guardrails
- No repeated or missing inputs allowed.
- `resolve_door_positions` requires wall axes, room boundaries, and wall network as inputs.
- `publish` is only valid when all required outputs are confirmed.

## Output
A complete architectural model with accurate door placements, unified wall networks, and spatially coordinated elements.
