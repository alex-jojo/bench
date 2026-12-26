# Door Position Resolution Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve scheduled door positions in model coordinates using existing plan calibration and wall network data to fulfill the target deliverable.

## Possible Strategies
1. Verify prerequisite outputs (assembled_plan, metric_mosaic, wall_network) are available
2. Execute door position resolution using available calibration data
3. Validate output meets required format and coordinates

## Retrieved Lessons
- **Dependency-fp12-r01**: Requires metric calibration and wall network data for accurate door positioning
- **Dependency-fp12-r07**: Emphasizes critical role of `resolve_door_positions` for publication success
- **Dependency-fp12-r17**: Highlights sequential dependency on spatial alignment data

## Execution Checklist
- [ ] Inspect current inventory to confirm availability of `assembled_plan`, `metric_mosaic`, and `wall_network`
- [ ] Execute `resolve_door_positions` to generate `door_positions` from existing wall network data
- [ ] Inspect inventory to verify `door_positions` is now available
- [ ] Use `publish` to export the completed deliverable

## Cautions
- Requires complete wall network and metric calibration; missing inputs will fail resolution
- Ensure all required outputs are confirmed before submission
- Publication will fail without valid `door_positions` in inventory

Current observations and environment feedback always override this skill.