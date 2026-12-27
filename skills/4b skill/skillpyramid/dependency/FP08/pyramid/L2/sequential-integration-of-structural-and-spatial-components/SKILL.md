---
name: sequential-integration-of-structural-and-spatial-components
description: |
  Unify sequential wall and room processing to assemble a complete floor-plan model through structured architectural workflows.
---

# Sequential Integration of Structural and Spatial Components  

## Purpose  
Unify sequential wall and room processing to assemble a complete floor-plan model through structured architectural workflows.  

## When to Use  
When the goal is to create a complete floor-plan model requiring systematic integration of structural elements (walls, floors) with spatial organization (rooms, door openings).  

## Inputs / Expected Context  
- Assembled plan fragments (east/west sheets)  
- Metric mosaic calibration  
- Wall axes and intersections  
- Starting stock of wall solids and room boundaries  

## Workflow  
1. **Extract wall axes** to establish spatial framework.  
2. **Split intersections** to define wall junctions.  
3. **Weld endpoints** to create coherent wall networks.  
4. **Build wall footprints** and extrude walls for structural base.  
5. **Trace rooms** to identify enclosed spaces and boundaries.  
6. **Build floor slabs** to define room floors.  
7. **Resolve door positions** to locate scheduled openings.  
8. **Cut openings** to integrate door placements into walls.  
9. **Publish** the final model after all artifacts are confirmed.  

## Verification  
Confirm all required outputs (floor slabs, walls with openings, assembled plan) are confirmed in the inventory and the final publish is accepted.  

## Constraints / Guardrails  
- Each step must be completed in sequence; skipping or reordering voids the candidate.  
- All required artifacts (walls, rooms, doors) must be explicitly resolved before publication.  
- Single-use processing: No redundant steps or repeated operations.  

## Output  
Complete floor-plan model validated through sequential integration of structural and spatial components.
