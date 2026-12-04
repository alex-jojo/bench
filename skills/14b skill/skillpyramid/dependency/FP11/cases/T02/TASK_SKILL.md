# Resolve Door Positions Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve door positions in model coordinates from an assembled plan with validated wall networks and split axes.

## Possible Strategies
1. Confirm availability of wall_network and split_axes from starting_stock
2. Execute resolve_door_positions operation directly (no prior processing needed)
3. Verify door_positions output is generated
4. Submit via publish tool when requirements are met

## Retrieved Lessons
- dependency-fp11-r12: Workflow for door position resolution using assembled axes and metric data
- dependency-fp11-r18: Reuse of wall network and split axes from floor-plan assembly
- dependency-fp11-r03: Direct delivery of door positions from model coordinate resolution

## Execution Checklist
1. [Inspect] Confirm wall_network and split_axes are in starting_stock
2. [Resolve Door Positions] Execute resolve_door_positions (requires wall_network and split_axes)
3. [Verify Output] Confirm door_positions appears in available_outputs
4. [Publish] Use publish tool when door_positions is confirmed

## Cautions
- Ensure wall_network and split_axes are fully validated before resolving positions
- Avoid redundant processing of wall footprints or floor slabs
- Confirm no missing inputs for resolve_door_positions
- Do not repeat prior processing steps that have already executed

Current observations and environment feedback always override this skill.