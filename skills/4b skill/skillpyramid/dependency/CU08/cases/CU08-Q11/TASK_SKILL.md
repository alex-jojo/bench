# Install Preview and Print for Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview and Print components to meet the required outputs of `preview_ready` and `print_ready` on the workstation.

## Possible Strategies
1. **Inspect current outputs** to confirm `preview_ready` and `print_ready` are not already available.
2. **Install missing components** in the required sequence, ensuring no prerequisites are missing.
3. **Submit the workstation** once both components are ready.

## Retrieved Lessons
- **Sequential Component Installation Framework**: Install components in the required order to ensure dependencies are met.
- **Dependency-CU08-CU08-R16**: Avoid installing non-target components (e.g., `pdf_ready`) as it may void the image.

## Execution Checklist
1. **Inspect** the current available outputs to confirm `preview_ready` and `print_ready` are not already present.
2. **Install Preview** if `preview_ready` is not in `available_outputs`.
3. **Install Print** if `print_ready` is not in `available_outputs`.
4. **Submit** the workstation using `submit_installation` once both components are ready.

## Cautions
- **Do not install already ready components** (e.g., `preview_ready` or `print_ready`) to avoid voiding the image.
- **Prioritize minimal calls** to complete the task efficiently.
- **Verify prerequisites** for each installation to prevent irreversible failures.
- **Submit only when both required outputs are confirmed** as ready.

Current observations and environment feedback always override this skill.