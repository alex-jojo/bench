# Door Position Resolution Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate door positions in model coordinates from source sheets through calibration, assembly, and resolution steps.

## Possible Strategies
1. Calibrate east and west fragments to establish metric alignment
2. Stitch calibrated fragments into an assembled plan
3. Create wall network through axis extraction, splitting, and endpoint welding
4. Resolve door positions using the assembled plan's coordinate system
5. Publish the final door positions output

## Retrieved Lessons
- **Calibration First**: `calibrate_east_sheet` and `calibrate_west_sheet` must precede `stitch_sheets` to establish metric alignment (dependency-fp10-r01)
- **Wall Network Dependency**: `resolve_door_positions` requires `wall_network` as input, which depends on `extract_wall_axes`, `split_intersections`, and `weld_endpoints` (dependency-fp10-r01)
- **Publication Sequence**: `resolve_door_positions` must execute before `publish` to ensure valid output (dependency-fp10-r07)

## Execution Checklist
1. **Calibrate Fragments**: 
   - Use `calibrate_east_sheet` and `calibrate_west_sheet` to create `east_metric` and `west_metric`
   - Confirm outputs are in inventory before proceeding

2. **Assemble Plan**: 
   - Execute `stitch_sheets` with available fragments to produce `assembled_plan`
   - Verify assembled plan is in inventory

3. **Create Wall Network**: 
   - Run `extract_wall_axes` to generate `wall_axes`
   - Execute `split_intersections` to produce `split_axes`
   - Use `weld_endpoints` to create `wall_network`
   - Ensure all intermediate outputs are available

4. **Resolve Door Positions**: 
   - Call `resolve_door_positions` with `assembled_plan` and `wall_network` as inputs
   - Confirm `door_positions` is generated

5. **Publish Output**: 
   - Use `publish` only when `door_positions` is confirmed in inventory
   - Ensure all required resources (work units, calls) are available

## Cautions
- Missing calibration steps will invalidate coordinate systems
- Omitting wall network creation will block door position resolution
- Premature publishing without `door_positions` will fail
- Verify all intermediate outputs are available before proceeding to next steps
- Resource limits (12 work units, 14 calls) must be respected throughout the workflow

Current observations and environment feedback always override this skill.