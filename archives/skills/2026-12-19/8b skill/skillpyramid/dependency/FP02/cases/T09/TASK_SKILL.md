# Construct Complete Floor-Plan Model

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate a complete floor-plan model (`complete_model`) with structured walls, floors, and door openings using an assembled plan and source sheets as starting stock.

## Possible Strategies
1. **Sequential Wall Construction**: Build wall footprints, extrude walls into solids, resolve door positions, and cut openings in sequence.  
2. **Floor Integration**: Construct floor slabs after wall completion to align with room boundaries.  
3. **Calibration**: Use assembled plan metrics to finalize the model before publication.  

## Retrieved Lessons
- **Wall Openings**: Use `resolve_door_positions` and `cut_openings` to integrate door openings (from `create-walls-with-openings`).  
- **Order Dependency**: Extrude walls (`extrude_walls`) before cutting openings (`cut_openings`), and build floor slabs (`build_floor_slabs`) after wall completion (from `dependency-fp02-r08`).  
- **Final Calibration**: Ensure `assembled_plan` and `metric_mosaic` are available for final validation (from `dependency-fp02-r20`).  

## Execution Checklist
- **Step 1**: Confirm `assembled_plan` and `source_sheets` are in inventory.  
- **Step 2**: Execute `build_wall_footprints` → `extrude_walls` to produce `wall_solids`.  
- **Step 3**: Run `resolve_door_positions` (requires `wall_network`) → `cut_openings` (uses `wall_solids` and `door_positions`) to generate `walls_with_openings`.  
- **Step 4**: Use `build_floor_slabs` (after `extrude_walls`) to create `floor_slabs` aligned with room boundaries.  
- **Step 5**: Verify all outputs (`walls_with_openings`, `floor_slabs`, `assembled_plan`, `metric_mosaic`) are present.  
- **Step 6**: Call `publish` only when all required artifacts are confirmed.  

## Cautions
- **Irreversible Failure**: Skipping `extrude_walls` or `resolve_door_positions` will void the model.  
- **Dependency Check**: Ensure `wall_network` (from starting stock) is available before cutting openings.  
- **No Parallel Steps**: Strict sequential execution is required; no shortcuts allowed.  
- **Final Validation**: Always inspect inventory before submission to avoid missing outputs.  

Current observations and environment feedback always override this skill.