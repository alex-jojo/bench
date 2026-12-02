workflow-dependency

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

```
# Workflow dependency skill

## Core rules
1. **Mandatory dependency chains**: 
   - `cut_openings` requires `door_positions` (from `resolve_door_positions`) and `room_boundaries` (from `trace_rooms`) as prerequisites
   - `trace_rooms` must execute after `split_intersections` and `weld_endpoints`
   - `build_floor_slabs` depends strictly on `trace_rooms` output
   - `cut_openings` requires both `wall_solids` (from `extrude_walls`) and `door_positions`

2. **Sequential validation**: 
   - Execute `inspect` immediately after every processing operation to validate available_outputs against dependency chains
   - Confirm `floor_slabs` exists via `build_floor_slabs` before any publication attempt if not in starting_stock

3. **Publication guardrails**: 
   - Require explicit verification of `door_positions` and `walls_with_openings` in inventory before invoking `publish`
   - Validate all required deliverables (e.g., `metric_mosaic`, `floor_slabs`) are present before final submission

```
