# Install Preview and Print

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview and Print components in the correct order to achieve the required outputs of `preview_ready` and `print_ready`.

## Possible Strategies
Install the Preview component first, then the Print component, ensuring all prerequisites are met. Submit when both components are ready.

## Retrieved Lessons
- **Sequential Installation**: Install components in the correct order to avoid voiding the image due to missing prerequisites.
- **Dependency Check**: Ensure all required components are already installed (e.g., `layout_ready` is present in starting stock).

## Execution Checklist
1. **Inspect Current State**: Confirm `preview_ready` and `print_ready` are not already available in `available_outputs`.
2. **Install Preview**: Use `install_preview` to install the Preview component. This produces `preview_ready`.
3. **Install Print**: Use `install_print` to install the Print component. This produces `print_ready`.
4. **Submit Installation**: Use `submit_installation` to submit the work image once both `preview_ready` and `print_ready` are confirmed in `available_outputs`.

## Cautions
- **Prerequisite Check**: Ensure all required components (e.g., `layout_ready`) are already installed before attempting to install Print.
- **Single-Use Rule**: Installing a component already ready or with missing prerequisites voids the image. Verify prerequisites are met before installation.
- **Work Units**: Each installation consumes a work unit. Monitor remaining work units to avoid exceeding limits.
- **Order Dependency**: While independent installations can be reordered, follow the sequence outlined in the strategy to avoid voiding the image.

Current observations and environment feedback always override this skill.