---
name: dependency-fp02-r06
description: |
  Provisional Skill: Wall Model Construction with Openings
---

### Provisional Skill: Wall Model Construction with Openings

**Observed Dependencies (from trajectory R06):**  
1. **`split_intersections`** (on `wall_axes`) must precede **`weld_endpoints`** to form a connected wall network.  
2. **`build_wall_footprints`** requires `wall_network` (from `weld_endpoints`) to generate wall base geometry.  
3. **`extrude_walls`** depends on `wall_footprints` to create full-height wall solids.  
4. **`resolve_door_positions`** must occur before **`cut_openings`** to define openings in model coordinates.  
5. **`cut_openings`** on `wall_solids` (post-extrusion) produces the final `walls_with_openings` required for delivery.  

**Applicability:**  
- Starting inventory included `assembled_plan`, `wall_axes`, and `metric_mosaic`, bypassing calibration/sheet-stitching steps.  
- Submission via **`publish`** is valid only when `walls_with_openings` is confirmed in inventory.  

**Unresolved Cases:**  
- Untested possibilities: Could `trace_rooms` or `build_floor_slabs` be omitted? (Not ruled out by this trajectory.)  
- Alternative orders: Could `resolve_door_positions` precede `extrude_walls`? (Not validated here; depends on input availability.)  

**Note:** This trajectory does not confirm universal rules (e.g., "always require `split_intersections` first"), only the sequence that succeeded in this case.

## Purpose
Delegate wall-opening generation to the shared `generate-walls-with-openings` skill, which encapsulates the sequence `extrude_walls` → `resolve_door_positions` → `cut_openings`.

## When to Use
When `wall_footprints` (from `build_wall_footprints`) are available, to produce `walls_with_openings` for deliverables requiring wall openings.

## Inputs / Expected Context
- `wall_footprints` (produced by `build_wall_footprints`)  

## Workflow
[reuse skill: generate-walls-with-openings | when: wall_footprints available | provides: walls_with_openings]

## Verification
Confirm `walls_with_openings` is in the inventory before proceeding to publication.

## Constraints / Guardrails
- `cut_openings` cannot be repeated; reusing it with missing inputs voids the candidate.  
- This skill assumes `wall_footprints` are already available; it does not handle their generation.  
- The shared `generate-walls-with-openings` skill ensures `extrude_walls` precedes `resolve_door_positions`.  

## Output
`walls_with_openings` (wall solids with scheduled openings).
