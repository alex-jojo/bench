---
name: complete-model-assembly-workflow
description: |
  Sequential dependency chain for assembling a complete architectural model with walls, floors, and door openings
---

### Complete Model Assembly Workflow

## Purpose
Orchestrate the sequential processing of fragmented drawings, wall networks, and room boundaries to produce a complete architectural model with required deliverables.

## When to Use
When assembling a model from calibrated fragments requiring wall extrusion, door positioning, floor slab construction, and publication readiness.

## Inputs / Expected Context
- Calibrated fragments (`east_metric`, `west_metric`)
- Source sheets for stitching (`stitch_sheets`)
- Wall axes and intersections (`extract_wall_axes`, `split_intersections`)
- Room boundaries and floor slab requirements

## Workflow
1. **Fragment Calibration**: Calibrate east/west sheets to create a unified coordinate system
2. **Sheet Assembly**: Stitch calibrated fragments into an assembled plan
3. **Wall Network Creation**: 
   - Extract and split wall axes
   - Weld endpoints to form continuous wall networks
4. **Wall Construction**: 
   - Build wall footprints from network
   - Extrude walls to create full-height solids
5. **Door Positioning**: 
   - Resolve door positions using wall networks
   - Cut openings in wall solids
6. **Floor Slab Construction**: 
   - Trace rooms from wall networks
   - Build floor slabs based on room boundaries
7. **Publication**: Validate all required outputs (`walls_with_openings`, `floor_slabs`, `room_boundaries`) before finalizing

## Verification
Confirm all prerequisite outputs exist in inventory before executing publication. Validate process score increments through sequential step completion.

## Constraints / Guardrails
- Each step's output is a prerequisite for subsequent operations
- Publication is invalid without complete deliverables
- Workflow order cannot be reordered without violating dependencies

## Output
A fully assembled architectural model with walls, floors, and door openings ready for publication
