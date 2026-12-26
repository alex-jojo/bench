---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Dependency Hierarchy
- **Structural First**: build_wall_footprints → extrude_walls → cut_openings → resolve_door_positions → weld_endpoints → split_intersections → trace_rooms
- **Flooring Later**: build_floor_slabs after room boundaries are established
- **Mandatory Chains**: wall_axes → split_axes → wall_network → door_positions → walls_with_openings

## Output Optimization
1. Start with final deliverables (e.g., floor_slabs) and work backward
2. Systematically chain outputs: split_axes → wall_network → door_positions → cut_openings
3. Leverage starting_stock: reuse assembled_plan, split_axes, and wall_solids to avoid redundant calculations

## Critical Workflow Sequence
1. **Foundational First**: build_floor_slabs → extrude_walls → cut_openings → resolve_door_positions → weld_endpoints → split_intersections → trace_rooms
2. **Dependency Order**: wall_network → wall_solids → openings → final assemblies
3. **Preprocessing**: split_intersections → weld_endpoints → trace_rooms → resolve_door_positions

## Validation Checkpoints
1. Inspect inventory after every 2-3 operations
2. Confirm floor_slabs, walls_with_openings, door_positions in available_outputs before publish
3. Validate prerequisite outputs (e.g., wall_solids) for complex operations
4. Avoid missing artifacts by tracing dependencies from starting_stock to deliverables

## Core Principles
- **Inventory Awareness**: Reuse starting_stock and prior outputs; never assume implicit generation
- **Failure Prevention**: Check available_outputs after each step; missing artifacts invalidate submissions
- **Efficiency**: Prioritize structural preparation (walls/networks) before rooms/slabs
- **Preprocessing**: Resolve door positions before cutting openings to prevent missing input errors
