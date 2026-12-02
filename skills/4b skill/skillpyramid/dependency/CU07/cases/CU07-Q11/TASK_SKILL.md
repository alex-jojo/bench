# Install Preview and Print for Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components to meet the required output of `preview_ready` and `print_ready`.

## Possible Strategies
1. Inspect the current state to confirm Preview and Print are not already ready.
2. Install missing components in sequence.
3. Submit the workstation once both components are ready.

## Retrieved Lessons
- **dependency-cu07-cu07-r06**: Verify prerequisites before installing Preview to avoid voiding the image.
- **dependency-cu07-cu07-r17**: Confirm sequential installation of components is valid when prerequisites are met.

## Execution Checklist
1. **Inspect** the current state to confirm `preview_ready` and `print_ready` are not already available.
2. **Install Preview** using `install_preview` if not already ready.
3. **Install Print** using `install_print` if not already ready.
4. **Submit** the workstation using `submit_installation` when both `preview_ready` and `print_ready` are confirmed.

## Cautions
- Avoid installing components that are already ready to prevent voiding the image.
- Ensure all prerequisites are met before installing any component.
- Verify component status before installation to comply with single-use rules.
- Use `inspect` to validate the current state before proceeding.