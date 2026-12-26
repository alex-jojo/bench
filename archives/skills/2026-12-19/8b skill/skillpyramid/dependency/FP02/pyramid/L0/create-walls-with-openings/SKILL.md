---
name: create-walls-with-openings
description: |
  Sequentially generate walls with openings using standardized wall preparation and door positioning.
---

### Skill: Create Walls with Openings

**Purpose**  
Produce `walls_with_openings` through a validated sequence of wall construction and opening integration.

**When to Use**  
When `wall_network` (generated via `split_intersections` and `weld_endpoints`) and starting stock include `assembled_plan`, `metric_mosaic`, `room_boundaries`, `split_axes`, `wall_axes`, and `wall_network`.

**Inputs / Expected Context**  
- `assembled_plan`  
- `metric_mosaic`  
- `room_boundaries`  
- `split_axes`  
- `wall_axes`  
- `wall_network`  
- Valid inventory progression confirming prior steps (e.g., `wall_footprints`, `wall_solids`)

**Workflow**  
1. **Build wall footprints** (`build_wall_footprints`) to generate `wall_footprints`.  
2. **Extrude walls** (`extrude_walls`) using `wall_footprints` to create `wall_solids`.  
3. **Resolve door positions** (`resolve_door_positions`) to determine `door_positions` (requires valid `wall_network`).  
4. **Cut openings** (`cut_openings`) using `wall_solids` and `door_positions` to produce `walls_with_openings`.  

**Verification**  
Confirm all intermediate outputs (`wall_footprints`, `wall_solids`, `door_positions`) are present before executing `cut_openings`. Validate `walls_with_openings` is generated only after full sequence completion.

**Constraints / Guardrails**  
- Strict sequential dependency: Steps must execute in order.  
- `wall_network` is mandatory; shortcuts (e.g., omitting `split_intersections`/`weld_endpoints`) are invalid per trajectory evidence.  
- Irreversible failure if any step’s input (e.g., `wall_solids`) is missing.  

**Output**  
`walls_with_openings` artifact ready for publication or downstream processing.
