# Install Preview and Submit

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview component and submit the work order to achieve the "preview_ready" output.

## Possible Strategies
1. Use the `inspect` tool to confirm the current state of available outputs.
2. Install the `install_preview` component if it is not already ready.
3. Submit the work order using `submit_installation` once the required output is achieved.

## Retrieved Lessons
- **component-installation-dependency-chain**: Follow the installation workflow for locked components.
- **dependency-chain-execution-framework**: Use the submission tool when all required outputs are ready.

## Execution Checklist
1. **Inspect Current State**: Use `inspect` to verify that "preview_ready" is not already present in the available outputs.
2. **Install Preview**: If "preview_ready" is missing, execute `install_preview` to install the component.
3. **Submit Order**: Once "preview_ready" is confirmed, use `submit_installation` to finalize the work order.

## Cautions
- **Prerequisite Check**: Ensure no prerequisites are missing for the Preview installation. The starting stock includes other components, but Preview is not listed as ready.
- **Work Units**: Confirm there are sufficient work units (11 available) to complete the installation and submission.
- **Single-Use Installation**: Installing a component that is already ready will void the image. The starting stock explicitly states Preview is not ready.
- **Submission Timing**: Submit only when all required outputs ("preview_ready") are confirmed ready.

Current observations and environment feedback always override this skill.