# Install Preview for Target Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview component to achieve the target output `preview_ready`, ensuring all prerequisites are met and the submission is valid.

## Possible Strategies
1. **Inspect Current State**: Verify which components are already available to avoid reinstalling already-ready components.
2. **Install Missing Components**: Install the Preview component if it is not already present in the available outputs.
3. **Submit When Ready**: Confirm `preview_ready` is achieved and submit the work order.

## Retrieved Lessons
- **Ordered Installation**: Follow the dependency chain to ensure all prerequisites are met (e.g., `install_runtime`, `install_glyph`, `install_font`, `install_screen` are already present).
- **Dependency Tracking**: The trajectory confirms that `install_preview` is the final step after prerequisite components are installed.

## Execution Checklist
1. **Inspect Available Outputs**: Use `inspect` to confirm `preview_ready` is not already present.
2. **Install Preview Component**: If `preview_ready` is not in `available_outputs`, execute `install_preview`.
3. **Submit Installation**: Once `preview_ready` is confirmed, use `submit_installation` to end the work order.

## Cautions
- **Avoid Reinstalling**: Do not install components that are already ready to prevent voiding the image.
- **Resource Management**: Ensure work units and calls are used efficiently, as each installation consumes a work unit.
- **Single-Use Constraint**: Installing a component with missing prerequisites voids the image, so verify all dependencies are met before installation.

Current observations and environment feedback always override this skill.