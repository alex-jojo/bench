# Door Position Resolution Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate door positions in model coordinates by assembling fragmented drawings, establishing wall networks, and resolving door positions through sequential calibration and geometric processing.

## Possible Strategies
1. **Sheet Assembly**: Combine east and west metric fragments into an assembled plan
2. **Wall Network Formation**: Extract and process wall axes to create a continuous wall network
3. **Structural Extrusion**: Convert 2D footprints into 3D wall solids
4. **Door Position Resolution**: Locate scheduled openings in model coordinates

## Retrieved Lessons
- **Wall Network Dependency**: `resolve_door_positions` requires a complete wall network (dependency-fp05-r01)
- **Sequential Processing**: Wall construction must follow sheet assembly (dependency-fp05-r16)
- **Extrusion Requirement**: Wall solids are prerequisite for door position resolution (dependency-fp05-r05)
- **Complete Model Validation**: Floor slabs and wall extrusion are mandatory for publication (dependency-fp05-r19)

## Execution Checklist
1. **Assemble Plan**: 
   - Use `stitch_sheets` on `east_metric` and `west_metric` to create `assembled_plan`
2. **Extract Axes**: 
   - Apply `extract_wall_axes` to `assembled_plan` for `wall_axes`
3. **Split Intersections**: 
   - Execute `split_intersections` on `wall_axes` to produce `split_axes`
4. **Form Network**: 
   - Run `weld_endpoints` on `split_axes` to generate `wall_network`
5. **Build Footprints**: 
   - Use `build_wall_footprints` to create `wall_footprints`
6. **Extrude Walls**: 
   - Apply `extrude_walls` to `wall_footprints` for `wall_solids`
7. **Resolve Positions**: 
   - Execute `resolve_door_positions` on `wall_solids` to produce `door_positions`
8. **Publish Output**: 
   - Use `publish` when `door_positions` is confirmed in inventory

## Cautions
- **Missing Network**: `resolve_door_positions` fails without complete `wall_network`
- **Incomplete Extrusion**: Wall solids (`wall_solids`) are required for accurate door positioning
- **Dependency Order**: Strict sequence is mandatory - no skipped phases
- **Resource Limits**: Monitor remaining calls (14 available) and work units (12 available)

Current observations and environment feedback always override this skill.