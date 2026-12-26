---
name: model-assembly-workflow
description: |
  Abstract skill representing coordinated model assembly with interdependent components
---

# Model Assembly Workflow with Component Dependencies

## Purpose
Coordinate sequential processing chains to assemble a complete model, ensuring interdependent components (floor slabs, walls with openings, door positions) are generated in required order with verified inventory completeness.

## When to Use
When assembling a complete model requiring interdependent components that must be generated in specific sequences, with explicit verification that all deliverable components are present in inventory before publication.

## Inputs / Expected Context
- Starting_stock containing calibrated fragments (east_metric, west_metric) and assembled_plan
- Pre-processed wall axes (wall_axes) and split intersections (split_axes)
- Inventory verification checks for required intermediate outputs

## Workflow
1. Process wall axes through splitting intersections and welding endpoints to form a connected wall network
2. Trace room boundaries from wall network to define spatial enclosures
3. Generate floor slabs from room boundaries
4. Resolve door positions using wall network and room boundaries
5. Extrude walls to create solid geometry
6. Cut openings in wall solids using resolved door positions
7. Verify inventory contains all required components (floor_slabs, walls_with_openings, door_positions)
8. Publish only when all deliverable components are confirmed in available_outputs

## Verification
Confirm all required deliverables (floor_slabs, walls_with_openings, door_positions) are explicitly listed in available_outputs and inventory before executing publish.

## Constraints / Guardrails
- Processing order must follow dependencies: axes processing → wall network → room tracing → component generation
- Cannot bypass required intermediate steps (e.g., trace_rooms before build_floor_slabs)
- Publication requires explicit verification of all component deliverables in inventory

## Output
Complete model with verified presence of all interdependent components: floor slabs, walls with openings, and door position data in model coordinates
