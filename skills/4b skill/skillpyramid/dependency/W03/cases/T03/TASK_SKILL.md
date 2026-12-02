# Produce Formed Core

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the `output:form_core` by executing the core-forming station and submit the completed product via `finish_work_order`.

## Possible Strategies
1. Directly execute `form_core` since no prior processing operations are required (starting_stock indicates no listed processing has been performed).
2. Confirm the output is available via `inspect` before submission.

## Retrieved Lessons
- **product-creation-pattern**: Core processing can be a standalone step when no prior operations are needed.
- **dependency-w03-r07**: `form_core` produces the required output without dependencies on other tools like `treat_core` or `calibrate_bench`.

## Execution Checklist
1. Run `form_core` to generate the formed core output.
2. Use `inspect` to verify `output:form_core` is available.
3. Submit the completed product via `finish_work_order`.

## Cautions
- No prerequisites are required as the starting stock indicates no prior processing.
- Ensure sufficient work units (24 available) for the `form_core` operation.
- Avoid repeating completed operations, as this permanently scraps the workpiece.