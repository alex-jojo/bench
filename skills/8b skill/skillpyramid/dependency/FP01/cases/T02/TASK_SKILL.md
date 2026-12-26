# Door Position Resolution Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate and publish door positions in model coordinates using existing wall network and axis data.

## Possible Strategies
1. Verify availability of required spatial data (split_axes, wall_network)
2. Execute door position resolution using calibrated plan data
3. Finalize deliverable through publication

## Retrieved Lessons
- **dependency-fp01-r01**: Assembled_plan calibration and wall network creation are prerequisites for door position resolution
- **complete-model-assembly-workflow**: Sequential processing ensures all required outputs are available before publication
- **dependency-fp01-r19**: Wall network assembly is critical but requires additional steps for complete model validation
- **dependency-fp01-r07**: Door position resolution depends on calibrated fragments and spatial data processing

## Execution Checklist
1. **Inspect inventory** to confirm split_axes and wall_network are available
2. **Resolve door positions** using the wall_network and split_axes data
3. **Publish** the door_positions output when all required deliverables are confirmed

## Cautions
- Requires split_axes and wall_network to be present in inventory
- Avoid redundant processing of calibrated outputs (east_metric, west_metric)
- Publication is invalid without complete deliverables (door_positions)
- Ensure no missing dependencies from starting stock (assembled_plan, source_sheets)

Current observations and environment feedback always override this skill.