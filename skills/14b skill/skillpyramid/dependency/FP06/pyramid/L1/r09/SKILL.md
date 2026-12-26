---
name: dependency-fp06-r09
description: |
  Provisional Skill: Floor-Plan Model Assembly
---

### Provisional Skill: Floor-Plan Model Assembly

**Supported Rules:**
1. **Wall Network Construction:**  
   - [reuse skill: wall-axis-network-construction | when: preparing wall geometry | provides: connected wall network]  
   - `build_wall_footprints` establishes wall footprints from the connected network.  
   - Observed in trajectory R09 (steps 1–3), these steps create `wall_network` and `wall_footprints`, required for subsequent wall operations.  

2. **Door Positioning Precedence:**  
   - `resolve_door_positions` must precede `cut_openings` to align openings with model coordinates.  
   - Trajectory R09 (step 4) confirms `door_positions` are generated before wall modification, but `cut_openings` was never executed.  

3. **Floor Slab Dependency:**  
   - `build_floor_slabs` requires `room_boundaries` (produced by `trace_rooms`).  
   - Trajectory R09 (step 5–6) validates this chain, but `floor_slabs` alone is insufficient for publication.  

**Applicability:**  
- To deliver `complete_model`, **`walls_with_openings`** (produced by `cut_openings`) is mandatory. Trajectory R09 failed publication despite `floor_slabs` because `cut_openings` was unexecuted.  
- `extrude_walls` (producing `wall_solids`) is likely a prerequisite for `cut_openings` (untested in this case).  

**Unresolved Cases:**  
- Whether `extrude_walls` is required before `cut_openings` (trajectory R09 did not test this).  
- Whether `metric_mosaic` or `assembled_plan` directly contributes to `complete_model` (their role remains unvalidated here).  

**Evidence-Ruled-Out Possibilities:**  
- `door_positions` alone (from `resolve_door_positions`) do not satisfy the "scheduled door openings" requirement; `cut_openings` is explicitly needed.  
- Reusing `wall_axes` from starting_stock without `split_intersections`/`weld_endpoints` is invalid (trajectory R09’s steps 1–3 confirm this chain).  

**Alternative Explanations:**  
- The publication failure might also stem from missing `wall_solids` (if `extrude_walls` is required).  
- `metric_mosaic` could be a red herring for this deliverable, as it was present in starting_stock but unused.

## Inputs / Expected Context
- `assembled_plan` (from starting_stock)
- `metric_mosaic` (from starting_stock or calibrate_mosaic)
- `wall_network` (produced by wall-axis-network-construction)
- `wall_footprints` (produced by build_wall_footprints)

## Workflow
1. [reuse skill: wall-axis-network-construction | when: preparing wall geometry | provides: connected wall network]
2. Use `build_wall_footprints` to establish wall footprints from the connected network

## Verification
Confirm `wall_network` and `wall_footprints` are present in inventory after execution

## Constraints / Guardrails
- Cannot be repeated once completed (single-use processing)
- Requires valid `assembled_plan` with calibrated geometry
- Must precede operations requiring connected wall topology
- `metric_mosaic` must be available for wall-axis-network-construction execution

## Output
`wall_network` (connected wall axis system), `wall_footprints` (wall footprint geometry)
