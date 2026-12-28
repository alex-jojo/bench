# Install Print for Requirement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component to achieve the required output `print_ready` when no other dependencies are present, based on the starting stock and available tools.

## Possible Strategies
Install the `print_ready` component directly since it is the required output and no prerequisites are listed in the starting stock. Verify that no other components are already installed, and submit the work order once `print_ready` is confirmed.

## Retrieved Lessons
- Lessons from dependency management skills about installing single-components when no prerequisites are present.
- The importance of ensuring no irreversible failures by avoiding redundant installations.

## Execution Checklist
1. **Inspect** the current state to confirm `print_ready` is not already installed and no other components are missing.
2. **Install** the `print_print` component using the `install_print` tool.
3. **Verify** that `print_ready` is marked as ready in `available_outputs`.
4. **Submit** the work order via `submit_installation` once `print_ready` is confirmed.

## Cautions
- Ensure the `print_ready` component is not already installed (as per starting stock).
- Avoid installing components that are already ready to prevent voiding the image.
- If `print_ready` fails due to an unlisted prerequisite, re-evaluate dependencies before retrying.