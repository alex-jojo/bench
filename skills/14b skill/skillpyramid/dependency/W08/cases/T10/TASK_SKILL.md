# Product Delivery with Core Reuse

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver a product when the treated core output is pre-existing in starting stock, avoiding redundant processing.

## Possible Strategies
Leverage pre-existing treated core output, verify no additional processing is required, then submit via deliver command.

## Retrieved Lessons
- **dependency-w08-r20**: Direct submission for pre-existing required outputs confirms that no processing is needed when the target output is already present.
- **dependency-w08-r01**: Treated core production with calibration reuse indicates calibration may be a prerequisite if not already completed.
- **dependency-w08-r17**: Packaging-station output dependency with reuse highlights the need to verify all delivery prerequisites are met.

## Execution Checklist
1. **Inspect** to confirm `output:treat_core` is available in `available_outputs`.
2. **Verify** no additional outputs are required for delivery by checking the work order's acceptance rules.
3. **Submit** using the `deliver` tool if all criteria are met.

## Cautions
- Must verify delivery rules don't require additional processing steps (e.g., calibration, packaging).
- Work units may be insufficient for unexpected processing needs if prerequisites are missing.
- Inspection is required before submission to confirm output completeness and validity.

Current observations and environment feedback always override this skill.