---
name: complete-model-construction
description: |
  A sequential workflow for assembling a complete architectural model through calibrated fragments, spatial resolution, and final validation.
---

# Complete Model Construction Workflow  

## Purpose  
Provide high-level guidance for constructing a complete floor-plan model by integrating calibrated fragments, resolving spatial relationships, and validating final outputs.  

## When to Use  
When assembling a model requiring calibrated fragments, wall networks, door positioning, and final artifact validation.  

## Inputs / Expected Context  
- Calibrated fragments (east/west sheets)  
- Assembled plan  
- Wall axes and intersections  
- Room boundaries  
- Required deliverables (floor slabs, walls with openings, door positions)  

## Workflow  
1. **Calibrate fragments** (east/west sheets) to generate metric consistency.  
2. **Stitch fragments** into an assembled plan for unified reference.  
3. **Extract wall axes** and split intersections to define wall networks.  
4. **Weld endpoints** to create coherent wall networks.  
5. **Build wall footprints** and extrude walls to form solids.  
6. **Resolve door positions** to map openings to model coordinates.  
7. **Cut openings** in walls to finalize openings.  
8. **Trace rooms** to define enclosed boundaries.  
9. **Build floor slabs** for enclosed rooms.  
10. **Validate all artifacts** in the inventory before publishing.  

## Verification  
Confirm all required outputs (`floor_slabs`, `walls_with_openings`, `door_positions`, `assembled_plan`) are present in the confirmed inventory.  

## Constraints / Guardrails  
- Tools must be executed in order to ensure dependencies (e.g., walls must exist before openings are cut).  
- Repeating completed processing voids the candidate.  
- Publication is permitted only when all artifacts are finalized.  

## Output  
A complete architectural model validated through calibrated fragments, resolved spatial relationships, and final artifact confirmation.
