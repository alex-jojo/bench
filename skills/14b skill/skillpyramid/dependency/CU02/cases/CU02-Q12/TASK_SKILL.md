# Preview and Print Submission Verification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Verify that preview_ready and print_ready are explicitly present in the image state and submit the work order without unnecessary installations.

## Possible Strategies
Confirm required outputs are present in starting_stock, then submit directly using the submit_installation tool. Avoid installing components already present to prevent image voiding.

## Retrieved Lessons
- **core-installation-prerequisites**: Pattern for prerequisite verification before higher-level installations.
- **dependency-cu02-cu02-r14**: Approach for validating starting_stock contents before proceeding.

## Execution Checklist
1. Confirm `preview_ready` and `print_ready` are explicitly listed in the starting_stock (already confirmed in initial observation).
2. Use `inspect` to verify these outputs are still present in `available_outputs` (optional but recommended for safety).
3. Submit using `submit_installation` when both required outputs are confirmed as ready.

## Cautions
- Do not attempt to reinstall `preview_ready` or `print_ready` as this will void the image.
- Ensure submission only occurs when both required outputs are explicitly ready in `available_outputs`.
- Avoid unnecessary installations to conserve work units and calls.

Current observations and environment feedback always override this skill.