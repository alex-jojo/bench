## Workflow dependency skill

### Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Key Rules
1. **Wall Openings Dependency Chain**: To produce walls_with_openings, first execute build_wall_footprints → extrude_walls (generating wall_solids). Resolve_door_positions must complete before cut_openings, which requires both wall_solids and door_positions as inputs. *Hard dependency: cut_openings may only execute after extrude_walls and resolve_door_positions are confirmed in inventory.*

2. **Floor Slabs Dependency**: build_floor_slabs requires room_boundaries from trace_rooms. If wall_network is needed for spatial coherence, weld_endpoints must precede trace_rooms. *Guardrail: build_floor_slabs must be explicitly called after trace_rooms and extrude_walls are confirmed in inventory.*

3. **Conditional Skipping**: Skip stitch_sheets and weld_endpoints only if assembled_plan and wall_network are present in starting_stock. Avoid redundant calibration steps if metric_mosaic or east/west_metric are already in inventory.

4. **Sequential Processing**: Prioritize trace_rooms → build_floor_slabs → build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings for deliverable completeness.