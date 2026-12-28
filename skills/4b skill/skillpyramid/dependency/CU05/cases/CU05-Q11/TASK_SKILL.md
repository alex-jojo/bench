# Preview and Print Installation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview and Print components to achieve the required outputs, leveraging existing supplied components and adhering to installation rules.

## Possible Strategies
1. **Inspect the current state** to confirm Preview and Print are not already ready.
2. **Install Preview** if not already available.
3. **Install Print** if not already available.
4. **Submit the work order** once both components are ready.

## Retrieved Lessons
- **Sequential Installation**: Install components in a valid order to avoid voiding the image (e.g., install Preview first, then Print).
- **Component Ordering**: Follow dependencies explicitly stated in tool descriptions to ensure prerequisites are met.

## Execution Checklist
1. **Inspect** the available outputs to verify `preview_ready` and `print_ready` are not already present.
2. **Install Preview** using `install_preview` if not ready.
3. **Install Print** using `install_print` if not ready.
4. **Submit** the work order with `submit_installation` when both `preview_ready` and `print_ready` are confirmed.

## Cautions
- **Avoid reinstalling** components already in `available_outputs` (e.g., `runtime_ready`, `text_ready`).
- **Ensure work units** are sufficient for required installations (11 units available, 2 required for Preview/Print).
- **Do not install components** with missing prerequisites (e.g., install Preview before Print if dependencies exist).
- **Submit only when** both `preview_ready` and `print_ready` are confirmed in `available_outputs`.