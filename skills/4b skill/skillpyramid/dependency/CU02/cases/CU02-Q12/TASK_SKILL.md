# Confirm Preview and Print Readiness

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Verify that the required outputs `preview_ready` and `print_ready` are confirmed as installed and submit the work order.

## Possible Strategies
1. **Inspect** the current state to confirm `preview_ready` and `print_ready` are already installed.
2. **Submit** the work order immediately if both outputs are confirmed.

## Retrieved Lessons
- **dependency-cu02-cu02-r11**: Ensures `preview_ready` is installed after `layout_ready` (though already confirmed in starting stock).
- **dependency-cu02-cu02-r20**: Delegates installation sequence management for text-related outputs (not required here).
- **dependency-cu02-cu02-r16**: Enforces dependency constraints to prevent invalid installations.

## Execution Checklist
- **Inspect** the available outputs to confirm `preview_ready` and `print_ready` are present.
- **Submit** the work order using `submit_installation` when both outputs are verified.

## Cautions
- Do not attempt to install `preview` or `print` components if they are already confirmed as ready (installation would void the image).
- Submission ends the work order immediately, so ensure both outputs are confirmed before proceeding.
- Environment feedback always overrides this skill; adjust actions based on real-time observations.