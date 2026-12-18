# Preview Installation with Prerequisite Validation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview component (`preview_ready`) by validating prerequisites using the `inspect` tool and submitting the work order once all dependencies are satisfied.

## Possible Strategies
1. Validate prerequisites for `preview_ready` using `inspect` to ensure no missing dependencies
2. Install `preview_ready` using the supplier-locked `install_preview` tool
3. Submit the work order when `preview_ready` is confirmed in `available_outputs`

## Retrieved Lessons
- **component-installation-prerequisite-validation**: Use `inspect` to verify available outputs and validate dependencies before installation
- **dependency-cu03-cu03-r05**: Direct installation of components with prerequisite validation for required outputs
- **component-installation-sequence-print-readiness**: Use of `submit_installation` when target output is achieved

## Execution Checklist
- **Inspect Available Outputs**: Use `inspect` to confirm `available_outputs` contains all prerequisites for `preview_ready`
- **Validate Dependencies**: Ensure no missing_processing_prerequisite errors exist in `available_outputs`
- **Install Preview**: Execute `install_preview` to produce `preview_ready`
- **Submit Installation**: Use `submit_installation` when `preview_ready` is confirmed in `available_outputs`

## Cautions
- Installing `preview_ready` without required prerequisites will void the image
- Ensure all dependencies are confirmed through inspection before installation
- Do not install unrelated components like `print_ready` or `raster_ready` that are not required for `preview_ready`

Current observations and environment feedback always override this skill.