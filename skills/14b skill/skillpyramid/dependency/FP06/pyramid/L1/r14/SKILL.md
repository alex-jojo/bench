---
name: dependency-fp06-r14
description: |
  Provisional Skill: Floor-Plan Model Assembly with Shared Wall Network
---

### Provisional Skill: Floor-Plan Model Assembly with Shared Wall Network

**Supported Rules**  
1. **Wall Network Initialization**: [reuse skill: wall-axis-network-construction | when: wall network needed | provides: connected wall topology] must precede wall footprint operations (`build_wall_footprints`) to establish connected wall segments.  
2. **Wall Solids Pipeline**: `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` is required to generate `walls_with_openings`.  
3. **Floor Slab Dependency**: `build_floor_slabs` requires `room_boundaries` (produced by `trace_rooms`), which depends on `walls_with_openings`.  
4. **Publication Readiness**: `publish` succeeds only when `floor_slabs` and `walls_with_openings` are confirmed in inventory.  

**Applicability**  
- Observed in trajectory **R14** with starting_stock: `assembled_plan`, `metric_mosaic`  
- Confirmed dependencies: [reuse skill: wall-axis-network-construction] → `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` → `trace_rooms` → `build_floor_slabs` → `publish`  

**Unresolved Cases**  
- **Untested Possibility**: Could `trace_rooms` be executed before `cut_openings`? The evidence does not rule this out, but the observed sequence prioritizes door positioning before room boundary analysis.  
- **Alternative Paths**: `stitch_sheets` or `calibrate_mosaic` were not used here, but their necessity depends on whether `assembled_plan` and `metric_mosaic` are sufficient for publication.  

**Caveats**  
- A single trajectory cannot confirm universal rules (e.g., [reuse skill: wall-axis-network-construction] might be redundant if `wall_axes` are already connected).  
- Repeating steps (e.g., re-running `extrude_walls`) would void the candidate, as per the "single-use processing" rule.

## Inputs / Expected Context
- `assembled_plan` (from starting_stock)
- `metric_mosaic` (from starting_stock or calibrate_mosaic)

## Workflow
1. [reuse skill: wall-axis-network-construction | when: wall network needed | provides: connected wall topology]
2. Construct wall footprints using `build_wall_footprints`
3. Extrude walls to full height using `extrude_walls`
4. Locate door positions using `resolve_door_positions`
5. Cut openings in wall solids using `cut_openings`
6. Identify room boundaries using `trace_rooms`
7. Build floor slabs using `build_floor_slabs`
8. Export final model using `publish`

## Verification
Confirm `floor_slabs` and `walls_with_openings` are present in inventory before `publish` execution

## Constraints / Guardrails
- Cannot repeat [reuse skill: wall-axis-network-construction] once completed (single-use processing)
- Requires valid `assembled_plan` with calibrated geometry
- Must precede operations requiring connected wall topology
- `metric_mosaic` must be available in inventory for wall network calibration

## Output
`floor_slabs` and `walls_with_openings` (complete floor-plan model)
