# Install Preview and Print for Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components to achieve the required outputs of `preview_ready` and `print_ready` while adhering to installation constraints.

## Possible Strategies
1. **Inspect** the current state to confirm that `preview_ready` and `print_ready` are not already achieved.
2. **Install** the `install_preview` tool to achieve `preview_ready`.
3. **Install** the `install_print` tool to achieve `print_ready`.
4. **Submit** the installation when both components are confirmed as ready.

## Retrieved Lessons
- **Component Readiness Checks**: Ensure `preview_ready` and `print_ready` are not already present in `available_outputs` before installation.
- **Sequential Installation Pattern**: Follow the order of installation to avoid voiding the image due to missing prerequisites.

## Execution Checklist
1. **Inspect** the current image to verify that `preview_ready` and `print_ready` are not already present.
2. **Install** the `install_preview` component to produce `preview_ready`.
3. **Install** the `install_print` component to produce `print_ready`.
4. **Submit** the installation using `submit_installation` when both outputs are confirmed as ready.

## Cautions
- **Avoid Installing Already Ready Components**: Installing a component that is already ready voids the image. Confirm readiness via `inspect` before installation.
- **Work Unit Management**: Each installation consumes one work unit. Ensure sufficient units are available for both installations.
- **Single-Use Installation**: Installing a component with missing prerequisites voids the image. Verify all prerequisites are met before installation.
- **Submit Only When Ready**: Submit only after confirming both `preview_ready` and `print_ready` are present in `available_outputs`.

Current observations and environment feedback always override this skill.