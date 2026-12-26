---
name: wall-preparation-sequence
description: |
  Execute the foundational sequence of wall preparation steps to generate wall network, footprints, and openings.
---

### Wall Preparation Sequence

**Purpose**  
Perform the essential workflow for wall preparation, including axis extraction, network welding, footprint building, extrusion, door resolution, and opening cuts.

**When to Use**  
When the target requires wall structures with openings and the inventory includes `assembled_plan` and `metric_mosaic`.

**Inputs / Expected Context**  
- `assembled_plan`  
- `metric_mosaic`  
- `wall_axes` (from `extract_wall_axes`)  
- `split_axes` (from `split_intersections`)  

**Workflow**  
1. **Extract Wall Axes**: Use `extract_wall_axes` to define wall axes.  
2. **Split Axes**: Apply `split_intersections` to split axes at crossings.  
3. **Weld Endpoints**: Execute `weld_endpoints` to form a coherent wall network.  
4. **Build Wall Footprints**: Use `build_wall_footprints` to create wall footprints.  
5. **Extrude Walls**: Run `extrude_walls` to generate wall solids.  
6. **Resolve Door Positions**: Call `resolve_door_positions` to locate openings.  
7. **Cut Openings**: Perform `cut_openings` to create walls_with_openings.  

**Verification**  
Confirm the presence of `walls_with_openings` and `wall_network` in the inventory after execution.

**Constraints / Guardrails**  
- Must be executed in the specified order.  
- Requires `assembled_plan` and `metric_mosaic` as prerequisites.  
- Cannot be repeated after completion due to single-use processing rules.

**Output**  
- `walls_with_openings`  
- `wall_network`  
- `wall_footprints`  
- `wall_solids`  
- `door_positions`
