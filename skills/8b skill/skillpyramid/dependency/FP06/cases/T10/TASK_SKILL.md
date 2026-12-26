# Door Position Resolution from Source Sheets

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve door positions in model coordinates from fragmented source sheets through calibrated wall preparation and sequential processing.

## Possible Strategies
1. Assemble fragmented source sheets into a unified plan
2. Calibrate spatial relationships across the plan
3. Extract and process wall geometry
4. Generate full-height wall solids
5. Cut scheduled openings in walls
6. Resolve door positions in model coordinates

## Retrieved Lessons
- **Wall Preparation Integration**: Door position resolution is encapsulated in the wall-preparation-sequence (dependency-fp06-r13), which requires assembled_plan and metric_mosaic as prerequisites
- **Calibration Dependency**: Metric calibration (calibrate_mosaic) must precede wall preparation (dependency-fp06-r01)
- **Sequential Processing**: Wall preparation must follow source sheet assembly and calibration (dependency-fp06-r10)

## Execution Checklist
1. **Stitch Sheets**: Execute `stitch_sheets` to assemble source_sheets into assembled_plan
2. **Calibrate Mosaic**: Run `calibrate_mosaic` to produce metric_mosaic
3. **Wall Preparation**: [reuse skill: wall-preparation-sequence | when: assembled_plan and metric_mosaic are available | provides: walls_with_openings, door_positions]
4. **Verify Inventory**: Confirm door_positions is in inventory using `inspect`
5. **Publish**: Execute `publish` to export the deliverable

## Cautions
- Requires sequential execution of stitching, calibration, and wall preparation
- Missing inputs (e.g., missing calibration outputs) will block door position resolution
- Cannot repeat processing after completion due to single-use rules
- Ensure all prerequisite outputs (assembled_plan, metric_mosaic) are present before wall preparation

Current observations and environment feedback always override this skill.

## Reuse Plan
[reuse skill: wall-preparation-sequence | when: the workflow needs wall-preparation-sequence | provides: Execute the foundational sequence of wall preparation steps to generate wall network, footprints, and openings.]