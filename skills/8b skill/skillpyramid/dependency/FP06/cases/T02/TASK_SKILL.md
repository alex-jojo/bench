# Door Position Resolution Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve door positions in model coordinates using wall network data and metric calibration to fulfill the target deliverable.

## Possible Strategies
Leverage the wall-preparation-sequence to generate door_positions, as it encapsulates the necessary steps for coordinate alignment with existing wall network and metric calibration artifacts.

## Retrieved Lessons
- **wall-preparation-sequence**: Provides a validated workflow to generate door_positions using wall_network and metric_mosaic.
- **dependency-fp06-r13**: Requires door_positions to be resolved before publication, ensuring the output is available for final submission.
- **dependency-fp06-r01**: Confirms that wall-preparation-sequence must be executed after metric_mosaic calibration and before publication.

## Execution Checklist
1. **Confirm Prerequisites**: Verify `assembled_plan` and `metric_mosaic` are available in the inventory.
2. **Execute Wall Preparation**: Run `wall-preparation-sequence` to generate `door_positions` (this includes resolving door positions via coordinate alignment).
3. **Validate Output**: Confirm `door_positions` is present in the inventory after execution.
4. **Publish Deliverable**: Use `publish` to export the deliverable once all required outputs are confirmed.

## Cautions
- Ensure `assembled_plan` and `metric_mosaic` are available before initiating the sequence.
- Do not repeat processing steps after completion due to single-use rules.
- Verify `door_positions` is in the inventory before calling `publish` to avoid invalid action formats.