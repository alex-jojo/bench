# Preview Installation Core

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview component to achieve `preview_ready` when it is not already available, ensuring all prerequisites are met and the work order is completed efficiently.

## Possible Strategies
1. **Inspect Current State**: Verify that `preview_ready` is not already in the available outputs.
2. **Install Preview**: Use the `install_preview` tool to install the component if it is missing.
3. **Submit Installation**: Confirm `preview_ready` is present and submit the work order.

## Retrieved Lessons
- **Prerequisite Check**: Ensure all required components (runtime, glyph, font, text, layout, pdf) are already installed as per starting stock.
- **Core Installation Pattern**: Leverage the `installation-sequence-core` skill for standardized prerequisite dependencies.

## Execution Checklist
1. **Inspect**: Use `inspect` to confirm `preview_ready` is not in `available_outputs`.
2. **Install Preview**: Execute `install_preview` if `preview_ready` is not already present.
3. **Submit**: Use `submit_installation` once `preview_ready` is confirmed in `available_outputs`.

## Cautions
- **Prerequisite Validation**: Ensure all required components are installed before attempting to install Preview to avoid voiding the image.
- **Single-Use Installation**: Installing a component already ready or with missing prerequisites voids the image and ends the order.
- **Work Unit Management**: Monitor remaining work units to avoid exceeding limits during installation.

Current observations and environment feedback always override this skill.