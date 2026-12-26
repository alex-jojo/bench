---
name: dependency-fp08-r09
description: |
  Provisional Skill: Floor-Plan Assembly Workflow
---

### Provisional Skill: Floor-Plan Assembly Workflow

**Established Rules from Observations (Trajectory R09):**  
- **Required sequence for walls_with_openings**:  
  `extrude_walls` → `resolve_door_positions` → `cut_openings`  
  *(Evidence: Missing `wall_solids` in starting_stock; `cut_openings` depends on wall_solids, which requires `extrude_walls`)*  

- **Dependency for complete_model**:  
  `walls_with_openings` and `floor_slabs` are required for submission.  
  *(Evidence: Publish failed despite `floor_slabs` and `door_positions`; `walls_with_openings` was never generated)*  

**Untested Possibility**:  
- Could `stitch_sheets` or `calibrate_mosaic` indirectly contribute to wall_solids?  
  *(Unresolved: No evidence links these tools to wall_solids; their outputs (assembled_plan, metric_mosaic) are unrelated to structural geometry)*  

**Evidence-Ruled-Out Cases**:  
- **No**: `build_wall_footprints` alone suffices for walls_with_openings.  
  *(Ruled out: `cut_openings` requires `wall_solids`, which `build_wall_footprints` does not produce)*  
- **No**: `trace_rooms` or `split_intersections` affect wall_solids generation.  
  *(Ruled out: These tools operate on planar axes/room boundaries, not 3D wall geometry)*  

**Alternative Explanations Preserved**:  
- If `extrude_walls` were omitted due to insufficient `wall_axes` (but `wall_axes` was in starting_stock).  
- If `cut_openings` could use `wall_footprints` instead of `wall_solids` (but tool definitions explicitly require wall_solids).  

**Actionable Insight**:  
Always verify `wall_solids` existence before invoking `cut_openings`. If missing, prioritize `extrude_walls` after [reuse skill: wall-network-and-room-boundary-generation | when: wall network required | provides: wall_network and room_boundaries].

## Inputs / Expected Context
- `wall_axes` from extracted planar geometry
- `assembled_plan` with metric calibration
- `split_axes` from intersection processing

## Verification
Confirm presence of both `wall_network` and `room_boundaries` in confirmed inventory via [reuse skill: wall-network-and-room-boundary-generation | when: wall network required | provides: wall_network and room_boundaries]

## Constraints / Guardrails
- Requires metric calibration through `assembled_plan`
- Cannot proceed without valid `wall_axes` input
- Outputs are prerequisites for door positioning and floor slab generation

## Output
- `wall_solids` (via `extrude_walls`)
- `walls_with_openings` (via `cut_openings`)

# Wall Network and Room Boundary Generation

## Purpose  
Delegate wall network and room boundary generation to a shared reusable skill for structural consistency  

## When to Use  
When wall axes (`wall_axes`) and split axes (`split_axes`) are available to derive structural networks and room enclosures  

## Inputs / Expected Context  
- `wall_axes` from extracted planar geometry  
- `split_axes` from intersection processing  

## Workflow  
[reuse skill: wall-network-and-room-boundary-generation | when: wall network required | provides: wall_network and room_boundaries]  

## Verification  
Confirm presence of both `wall_network` and `room_boundaries` in confirmed inventory  

## Constraints / Guardrails  
- Requires valid `wall_axes` input  
- Cannot proceed without prior axis splitting (`split_intersections`)  
- Outputs are prerequisites for door positioning, floor slabs, and wall openings  

## Output  
- `wall_network` (connected structural framework)  
- `room_boundaries` (enclosed spatial definitions)
