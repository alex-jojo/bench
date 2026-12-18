---
name: wall-network-dependency-workflow
description: |
  Standardized sequence for creating wall networks and enabling downstream architectural operations through axis extraction, intersection splitting, and endpoint welding
---

### Wall Network Dependency Workflow

#### **Purpose**
Establishes a foundational workflow for generating wall networks through axis extraction, intersection splitting, and endpoint welding, which are prerequisites for door resolution, room tracing, and slab construction.

#### **When to Use**
- When resolving door positions (`resolve_door_positions`) requires a validated wall network
- When tracing rooms (`trace_rooms`) depends on structured wall axes
- When constructing floor slabs (`build_floor_slabs`) needs defined room boundaries

#### **Inputs / Expected Context**
- Starting stock with wall axes (`wall_axes`) or fragmented plans (`assembled_plan`)
- Available tools: `extract_wall_axes`, `split_intersections`, `weld_endpoints`, `resolve_door_positions`, `trace_rooms`, `build_floor_slabs`

#### **Workflow**
1. **Axis Extraction**: Use `extract_wall_axes` to identify wall axes across the plan  
2. **Intersection Splitting**: Apply `split_intersections` to break axes at crossings  
3. **Network Formation**: Execute `weld_endpoints` to create a continuous wall network  
4. **Door Resolution**: Call `resolve_door_positions` using the formed wall network  
5. **Room Tracing**: Leverage the wall network for `trace_rooms` to define room boundaries  
6. **Floor Slab Construction**: Use room boundaries to execute `build_floor_slabs`

#### **Verification**
- Confirm `wall_network` is in inventory before door/room operations  
- Validate sequential execution of axis processing before resolution/tracing

#### **Constraints / Guardrails**
- Requires exact sequence: extract → split → weld → resolve/trace  
- Single-use operations: cannot repeat `weld_endpoints` after network formation  
- Failure at any step voids subsequent operations

#### **Output**
- `wall_network` as prerequisite for door position resolution and room boundary tracing  
- Enables downstream operations like `build_floor_slabs` and `cut_openings`
