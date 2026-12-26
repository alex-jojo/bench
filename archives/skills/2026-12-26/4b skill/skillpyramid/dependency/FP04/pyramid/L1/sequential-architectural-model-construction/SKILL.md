---
name: sequential-architectural-model-construction
description: |
  A high-level pattern for building architectural models through sequential tool application.
---

# Sequential Architectural Model Construction

## Purpose
Define a standardized workflow for developing architectural models by sequentially applying tools to prepare foundations, define spatial relationships, process openings, and finalize the model.

## When to Use
For tasks requiring sequential tool application in architectural modeling, particularly when dependencies between intermediate outputs are critical.

## Inputs / Expected Context
- Starting stock containing foundational elements (e.g., wall_axes, split_axes)
- Available outputs from prior steps (e.g., wall_solids, room_boundaries)
- Work order specifying deliverables (e.g., complete_model, walls_with_openings)

## Workflow
1. **Prepare Structural Foundations**  
   - Use `extrude_walls` to generate wall_solids  
   - Apply `build_wall_footprints` to create base structures  

2. **Define Spatial Relationships**  
   - Process `split_intersections` to refine axis connections  
   - Execute `weld_endpoints` to create coherent wall networks  
   - Use `trace_rooms` to identify room boundaries  

3. **Process Openings**  
   - Resolve `door_positions` to locate scheduled openings  
   - Apply `cut_openings` to modify wall_solids into walls_with_openings  

4. **Finalize the Model**  
   - Build `floor_slabs` using room_boundaries  
   - Stitch fragments with `stitch_sheets` to create assembled_plan  
   - Publish final deliverables (e.g., complete_model) only when all artifacts are confirmed  

## Verification
- Confirm all intermediate outputs (e.g., wall_network, room_boundaries) are present in available_outputs  
- Validate that final deliverables (e.g., complete_model) are published only after all required artifacts are confirmed  

## Constraints / Guardrails
- Maintain strict order dependencies between steps (e.g., wall_solids must precede cut_openings)  
- Avoid repeating completed processing steps  
- Ensure all required outputs are present in available_outputs before publication  

## Output
A standardized, sequential workflow for architectural model development that ensures dependency chains, intermediate artifact reuse, and publication thresholds are met.
