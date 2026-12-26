---
name: architectural-model-construction-pattern-workflow
description: |
  A canonical workflow for decomposing architectural model tasks into sequential processing of fragments, axes, walls, and openings to produce validated model outputs.
---

# Architectural Model Construction Pattern-Workflow  

## Purpose  
A high-level abstraction of the sequential decomposition strategy for constructing architectural models through fragment calibration, axis processing, wall modeling, and opening resolution.

## When to Use  
When constructing architectural models requiring fragment calibration, axis processing, wall modeling, and opening resolution to generate deliverables like floor slabs, walls_with_openings, or door_positions.

## Inputs / Expected Context  
- Starting stock fragments (e.g., east/west sheets)  
- Available wall axes, split axes, and wall networks  
- Pre-existing assembled plans or calibrated metrics  
- Required deliverables (e.g., floor slabs, walls_with_openings, door_positions)  

## Workflow  
1. **Fragment Calibration**: Calibrate individual fragments (east/west sheets) to create a unified coordinate system.  
2. **Axis Processing**: Extract and split wall axes to define wall networks and intersections.  
3. **Wall Modeling**: Weld endpoints into coherent wall networks, trace room boundaries, and extrude walls to generate solids.  
4. **Opening Resolution**: Resolve door positions and cut openings in walls using calibrated metrics.  
5. **Structure Generation**: Build floor slabs and wall footprints based on room boundaries and wall networks.  
6. **Final Validation**: Stitch fragments, validate all outputs (e.g., walls_with_openings, door_positions), and publish the complete model.  

## Verification  
- All required outputs (e.g., floor_slabs, walls_with_openings) must be confirmed in `available_outputs`.  
- `publish` is only valid after all artifacts are validated in the inventory.  

## Constraints / Guardrails  
- Processing steps are single-use and irreversible once completed.  
- Missing intermediate outputs (e.g., wall_solids, room_boundaries) invalidate deliverables.  
- Calibration and stitching steps are critical for fragment alignment.  

## Output  
A complete architectural model validated through sequential processing of fragments, axes, walls, and openings, with all required artifacts confirmed in the inventory.
