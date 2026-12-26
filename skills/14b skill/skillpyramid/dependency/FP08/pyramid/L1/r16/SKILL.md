---
name: dependency-fp08-r16
description: |
  Provisional Skill: Floor-Plan Completion Workflow with Reused Wall Network Generation
---

### Provisional Skill: Floor-Plan Completion Workflow

**Supported Rules:**  
1. **Extrude Walls First**: `extrude_walls` must precede `cut_openings` to generate `wall_solids` (required for door openings).  
2. **Room Boundaries Dependency**: `trace_rooms` is needed to define room boundaries before building floor slabs.  
3. **Door Positioning Sequence**: `resolve_door_positions` must occur before `cut_openings` to align openings with model coordinates.  
4. **Publication Readiness**: Submit only when `floor_slabs` and `walls_with_openings` are confirmed in inventory (observed in trajectory R16).  

**Applicability:**  
- This sequence succeeded in trajectory R16 with starting_stock including `wall_footprints` and `wall_network`.  
- Assumes `assembled_plan` and `metric_mosaic` are pre-calibrated (no need for `stitch_sheets` or fragment calibrations here).  

**Unresolved Cases:**  
- **Untested Possibility**: Could `split_intersections` or `weld_endpoints` be required if wall_network integrity is compromised? (Not ruled out by this evidence.)  
- **Alternative Paths**: Might `build_wall_footprints` precede `extrude_walls` in other cases? (Not required here, but not universally excluded.)  

**Observations from R16:**  
- `extrude_walls` → `trace_rooms` → `build_floor_slabs` → `resolve_door_positions` → `cut_openings` → `publish` completed the task with 6 calls.  
- Evidence rules out needing `calibrate_east_sheet`/`calibrate_west_sheet` here, as `metric_mosaic` was already present.  

**Note**: A single trajectory cannot confirm universal dependencies; this workflow is provisional for similar instances with pre-assembled plans.

# Floor-Plan Completion Workflow with Reused Wall Network Generation

## Purpose
Complete floor-plan tasks by reusing a shared wall network and room boundary generation process, then executing dependent operations

## When to Use
When finalizing floor slabs and wall openings after wall network generation is already complete

## Inputs / Expected Context
- `wall_footprints` from initial plan layout
- `assembled_plan` with metric calibration
- `metric_mosaic` from prior calibration

## Workflow
1. [reuse skill: wall-network-and-room-boundary-generation | when: wall axes available | provides: wall network and room boundaries]
2. Extrude walls to full height (`extrude_walls`)
3. Build floor slabs using room boundaries (`build_floor_slabs`)
4. Resolve door positions in model coordinates (`resolve_door_positions`)
5. Cut scheduled openings in wall solids (`cut_openings`)
6. Publish final deliverables when inventory is complete (`publish`)

## Verification
Confirm presence of both `floor_slabs` and `walls_with_openings` in confirmed inventory

## Constraints / Guardrails
- Requires pre-existing `wall_footprints` and `assembled_plan`
- Cannot proceed without valid `metric_mosaic` calibration
- Outputs are prerequisites for door positioning and floor slab generation

## Output
- `floor_slabs` (room-specific structural floors)
- `walls_with_openings` (finalized wall elements with door cutouts)
