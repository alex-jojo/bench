# Wall Openings Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate walls_with_openings by extruding wall network into solids, resolving door positions, and cutting openings with precise coordinates.

## Possible Strategies
1. Verify wall_network completeness from starting stock
2. Extrude walls to create wall_solids (requires wall_footprints)
3. Resolve door positions using wall_solids and existing axes data
4. Execute cut_openings with door_positions and wall_solids

## Retrieved Lessons
- **wall-network-dependency-workflow**: Axis extraction and endpoint welding form the foundation for door resolution and room tracing
- **dependency-fp09-r05**: Validated sequence for wall model construction (build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings)
- **dependency-fp09-r07**: Door position resolution requires wall_solids or openings data

## Execution Checklist
- **Verify wall_network**: Confirm presence in inventory (already in starting_stock)
- **Build wall_footprints**: Execute `build_wall_footprints` to generate required input for extrusion
- **Extrude walls**: Run `extrude_walls` to create wall_solids from footprints
- **Resolve door positions**: Use `resolve_door_positions` with wall_solids and available axes data (split_axes/wall_axes)
- **Cut openings**: Perform `cut_openings` with wall_solids and generated door_positions
- **Submit deliverable**: Call `publish` only when walls_with_openings is confirmed in inventory

## Cautions
- Ensure wall_footprints are created before extrusion (starting_stock lacks this output)
- Monitor work unit consumption (4 units required for core operations)
- Validate sequential execution: extrusion must precede door resolution/opening cuts
- Do not repeat completed operations (single-use processing rule)

Current observations and environment feedback always override this skill.