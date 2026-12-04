# Door Position Assembly Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Extract door positions from a calibrated floor-plan model when starting stock includes assembled_plan and metric_mosaic

## Possible Strategies
Leverage pre-assembled plan data and metric calibration outputs to directly resolve door positions through the resolve_door_positions operation

## Retrieved Lessons
- dependency-fp10-r10: Confirmed that resolve_door_positions must be executed after plan assembly and calibration are complete
- wall-component-assembly-sequence: Shows that door position resolution depends on finalized wall geometry (though not required here)
- dependency-fp10-r09: Highlights that door positions must be resolved before wall openings can be cut, but this is not required for this specific deliverable

## Execution Checklist
1. Inspect available_outputs to confirm presence of assembled_plan and metric_mosaic
2. Execute resolve_door_positions to generate door_positions
3. Verify door_positions appears in confirmed inventory
4. Use publish tool to submit deliverable when all requirements are met

## Cautions
- Ensure assembled_plan is properly calibrated (metric_mosaic confirms this)
- Do not execute resolve_door_positions before plan calibration is complete
- This skill assumes no additional wall processing is required beyond position resolution
- If wall_network or split_axes are missing, consider if additional preprocessing is needed

Current observations and environment feedback always override this skill.