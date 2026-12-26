# Door Position Resolution from Source Sheets

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve scheduled door positions in model coordinates by sequentially calibrating fragmented drawings, constructing a wall network, and applying geometric alignment.

## Possible Strategies
1. Stitch source sheets into a unified plan using metric calibration
2. Extract and process wall axes for network construction
3. Resolve door positions using the calibrated wall network

## Retrieved Lessons
- **Wall network calibration** (dependency-fp05-r05) is required for accurate door positioning
- **Sequential processing** (dependency-fp05-r11) ensures prerequisite outputs are available
- **Sheet calibration** (dependency-fp05-r01) aligns fragments for coherent geometry

## Execution Checklist
1. **Stitch Sheets**: Execute `stitch_sheets` on `source_sheets` to produce `assembled_plan`  
   *Input*: source_sheets  
   *Output*: assembled_plan  

2. **Calibrate Fragments**:  
   - Run `calibrate_east_sheet` → produces `east_metric`  
   - Run `calibrate_west_sheet` → produces `west_metric`  

3. **Extract Axes**: Execute `extract_wall_axes` on `assembled_plan` → produces `wall_axes`  

4. **Split Intersections**: Run `split_intersections` on `wall_axes` → produces `split_axes`  

5. **Weld Endpoints**: Execute `weld_endpoints` on `split_axes` → produces `wall_network`  

6. **Resolve Positions**: Run `resolve_door_positions` on `wall_network` → produces `door_positions`  

## Cautions
- Missing calibration steps (east/west) will invalidate coordinate alignment
- Wall network construction requires sequential axis processing
- Cannot reuse completed steps (e.g., `resolve_door_positions` cannot be rerun)
- Requires `assembled_plan` as prerequisite for all subsequent operations

Current observations and environment feedback always override this skill.