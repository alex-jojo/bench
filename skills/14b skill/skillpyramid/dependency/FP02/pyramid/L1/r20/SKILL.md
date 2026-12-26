---
name: dependency-fp02-r20
description: |
  Provisional Skill: Floor-Plan Model Assembly Workflow (with shared wall-opening generation)
---

# Floor-Plan Model Assembly Workflow

## Purpose  
Assemble a complete floor-plan model with walls, floors, and openings by integrating foundational construction and shared wall-opening generation.

## When to Use  
When `assembled_plan`, `wall_network`, and `room_boundaries` are in `starting_stock`, and wall-opening generation requires `walls_with_openings` for deliverable completeness.

## Inputs / Expected Context  
- `assembled_plan` (from `stitch_sheets`)  
- `wall_network` (from `weld_endpoints`)  
- `room_boundaries` (from `trace_rooms`)  
- `starting_stock` artifacts (e.g., `floor_slabs`, `wall_footprints`)  

## Workflow  
1. Execute `build_floor_slabs` (no inputs) to create the room floor slabs.  
2. Execute `build_wall_footprints` (no inputs) to construct the wall footprints.  
3. [reuse skill: generate-walls-with-openings | when: wall_footprints available | provides: walls_with_openings]  

## Verification  
Confirm `walls_with_openings`, `floor_slabs`, and all `starting_stock` artifacts are in inventory before invoking `publish`.

## Constraints / Guardrails  
- `build_floor_slabs` must precede `extrude_walls` (via the reused skill).  
- Repeating operations (e.g., re-running `build_floor_slabs`) voids the candidate.  
- `publish` succeeds only when `walls_with_openings`, `floor_slabs`, and all `starting_stock` artifacts are confirmed in inventory.  
- Untested: Whether `trace_rooms` or `split_intersections` could be omitted if `room_boundaries` and `split_axes` are already in `starting_stock`.  

## Output  
Complete floor-plan model with `floor_slabs`, `walls_with_openings`, and all `starting_stock` artifacts confirmed in inventory.
