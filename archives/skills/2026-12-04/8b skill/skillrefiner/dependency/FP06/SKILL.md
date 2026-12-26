workflow-dependency

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Core dependencies
1. **Structural precedence**: `trace_rooms → build_floor_slabs` (room boundaries must be defined before slab construction)
2. **Wall system hierarchy**: `build_wall_footprints → extrude_walls → cut_openings` (footprints → solids → openings)
3. **Door integration**: `resolve_door_positions → cut_openings` (door positions must be resolved before openings are cut)
4. **Model completeness**: `stitch_sheets → calibrate_mosaic` (assembled plan required before metric calibration)

### Publication guardrails
- `publish` requires explicit presence of `walls_with_openings`, `floor_slabs`, and `assembled_plan` in available_outputs
- `publish` must only execute after all structural components (walls, openings, slabs) are confirmed in inventory

### Validation rules
- Reuse supplied outputs but verify their presence in available_outputs before assuming completeness
- Execute only missing processing steps required for the requested deliverable
- Never skip dependency verification steps that impact final deliverable integrity