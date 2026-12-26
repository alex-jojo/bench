---
name: sequential-floor-plan-assembly
description: |
  High-level workflow for assembling complete floor-plan models from fragmented data
---

### Sequential Workflow for Complete Floor-Plan Model Assembly

## Purpose
Orchestrate the structured sequence of operations required to generate a complete floor-plan model, including walls with openings, floor slabs, and room boundaries.

## When to Use
When assembling floor plans from fragmented drawings, requiring calibration, geometric alignment, and artifact generation in a defined order.

## Inputs / Expected Context
- Fragmented plan data (assembled_plan, source_sheets)
- Calibration artifacts (metric_mosaic, east_metric, west_metric)
- Wall network prerequisites (wall_axes, split_axes)
- Room boundary requirements (room_boundaries)

## Workflow
1. **Calibrate** fragmented plans to a common frame ([reuse skill: calibrate_mosaic | when: assembled_plan | provides: metric_mosaic])
2. **Extract** wall axes across the plan ([reuse skill: extract_wall_axes | when: metric_mosaic | provides: wall_axes])
3. **Split** axes at intersections to resolve geometries ([reuse skill: split_intersections | when: wall_axes | provides: split_axes])
4. **Weld** endpoints into a coherent wall network ([reuse skill: weld_endpoints | when: split_axes | provides: wall_network])
5. **Resolve** door positions using the wall network ([reuse skill: resolve_door_positions | when: wall_network | provides: door_positions])
6. **Cut** openings in walls based on door positions ([reuse skill: cut_openings | when: door_positions | provides: walls_with_openings])
7. **Trace** enclosed rooms from the wall network ([reuse skill: trace_rooms | when: wall_network | provides: room_boundaries])
8. **Build** floor slabs using room boundaries ([reuse skill: build_floor_slabs | when: room_boundaries | provides: floor_slabs])
9. **Publish** final deliverables (walls_with_openings, floor_slabs, room_boundaries)

## Verification
Confirm all required outputs (walls_with_openings, floor_slabs, room_boundaries) are present before final submission.

## Constraints / Guardrails
- Steps must execute in strict sequence; skipping any step voids the workflow
- Calibration must precede axis extraction
- Wall network formation is prerequisite for door resolution and room tracing
- Floor slabs require defined room boundaries

## Output
Complete floor-plan model with walls, openings, floor slabs, and room boundaries ready for submission
