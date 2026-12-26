# Complete Floor-Wall Model Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete architectural model with floors, walls, and door openings using calibrated spatial data and available drawing fragments.

## Possible Strategies
1. Build room floor slabs from existing boundaries
2. Extrude wall footprints into 3D solids
3. Apply door positions to create openings
4. Validate spatial coherence through calibration

## Retrieved Lessons
- **Wall Extrusion and Openings**: `extrude_walls` must precede `cut_openings` to generate `wall_solids` required for openings (dependency-fp12-r09)
- **Completion Sequence**: `build_floor_slabs` → `extrude_walls` → `cut_openings` → `publish` (dependency-fp12-r20)
- **Floor/Wall Construction**: `build_floor_slabs` and `extrude_walls` are mandatory when `wall_footprints` and `door_positions` are available (dependency-fp12-r17)

## Execution Checklist
- Confirm `floor_slabs` is created using `build_floor_slabs` (required for base structure)
- Generate `wall_solids` via `extrude_walls` (using existing `wall_footprints` from starting stock)
- Execute `cut_openings` with `door_positions` (already in starting stock) to produce `walls_with_openings`
- Verify `metric_mosaic` and `room_boundaries` are present from starting stock
- Use `publish` when all required outputs (`floor_slabs`, `walls_with_openings`, `room_boundaries`, `metric_mosaic`) are confirmed

## Cautions
- Assumes `wall_footprints` and `door_positions` are already available in starting stock
- Requires proper ordering of wall extrusion before opening cuts
- Verify all required outputs are present before submission
- Starting stock must contain `metric_mosaic` and `room_boundaries` for calibration
- No evidence confirms alternative sequences for wall construction or axis processing