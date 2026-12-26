---
name: dependency-fp08-r12
description: |
  Provisional Skill: Floor Slab Delivery Workflow with Reuse
---

### Provisional Skill: Floor Slab Delivery Workflow

**Supported Rule:**  
To deliver floor slabs for enclosed rooms (`floor_slabs`), the following dependencies must be satisfied:  
1. **`wall_network`** and **`room_boundaries`** are generated via shared wall processing (reuse reference).  
2. **`build_wall_footprints`** requires **`wall_footprints`** (produced separately).  
3. **`build_floor_slabs`** requires **`room_boundaries`** (from shared processing).  
4. **`publish`** requires **`floor_slabs`** in confirmed inventory.  

**Applicability:**  
- Starting stock includes `assembled_plan`, `split_axes`, and `wall_axes`, but not `wall_footprints` or `wall_network`.  
- Trajectory R12 demonstrates the sequence:  
  [reuse wall-network-and-room-boundary-generation] → `build_wall_footprints` → `build_floor_slabs` → `publish` (accepted).  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Untested:** Whether `extrude_walls` or `cut_openings` could be omitted if door positions are irrelevant to floor slabs.  
- **Ruled Out:** Calibrating fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) or the mosaic (`calibrate_mosaic`) are unnecessary for this task, as `metric_mosaic` is already in starting stock.  

**Residual Uncertainty:**  
A single trajectory cannot confirm if `weld_endpoints` is strictly required (e.g., could `wall_footprints` be derived from `wall_axes` directly?). Alternative paths involving `split_intersections` or `resolve_door_positions` remain unvalidated.  

**Cited Evidence:**  
- Trajectory R12 steps 1–5, observations confirming `floor_slabs` and `room_boundaries` as prerequisites for publication.  
- Starting stock excludes `wall_footprints` and `wall_network`, necessitating their explicit construction.

---

# Floor Slab Delivery Workflow

## Purpose
Deliver floor slabs for enclosed rooms by reusing wall network and room boundary generation, then building wall footprints and slabs

## When to Use
When delivering floor slabs for rooms that require wall network and room boundary data, but not door positioning or wall openings

## Inputs / Expected Context
- `assembled_plan` with metric calibration
- `split_axes` from intersection processing
- `wall_axes` from extracted planar geometry

## Workflow
1. [reuse skill: wall-network-and-room-boundary-generation | when: preparing for floor slabs | provides: wall_network and room_boundaries]
2. Construct wall footprints from planar geometry (`build_wall_footprints`)
3. Generate floor slabs using room boundaries (`build_floor_slabs`)
4. Export final deliverable (`publish`)

## Verification
Confirm presence of `floor_slabs` in confirmed inventory and successful reuse of wall network/room boundaries

## Constraints / Guardrails
- Requires metric calibration through `assembled_plan`
- Cannot proceed without valid `wall_axes` input
- Outputs are prerequisites for door positioning and wall opening operations

## Output
- `floor_slabs` (final deliverable for enclosed rooms)
