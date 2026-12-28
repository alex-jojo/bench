# Preview and Print Installation Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components in a work order when they are not already available in the starting stock. The goal is to ensure both `preview_ready` and `print_ready` outputs are confirmed as ready through inspection before submission.

## Possible Strategies
1. **Inspect the current state** to confirm that `preview_ready` and `print_ready` are not already available in `available_outputs`.
2. **Install the missing components** in any order, as they have no explicit dependencies on other components (based on the task's starting stock and required outputs).
3. **Submit the work image** once both `preview_ready` and `print_ready` are confirmed as ready.

## Retrieved Lessons
- **Component Installation Dependency-Sequence Management**: Ensure installations are single-use and follow dependency rules. While Preview and Print may not have explicit dependencies, the starting stock includes components that could be prerequisites (e.g., `runtime_ready`, `font_ready`, etc.).
- **Screen Installation Sequence Pattern**: The sequence for screen installation (e.g., `runtime`, `glyph`, `font`, `layout`, `pdf`, `screen`) suggests that prior components may be prerequisites for later ones. However, in this task, only Preview and Print are required, so the sequence is simplified.
- **Required Output Validation**: Install only components needed for the required outputs (`preview_ready` and `print_ready`). Avoid redundant installations that could void the image.

## Execution Checklist
1. **Inspect the current state** using `inspect` to verify that `preview_ready` and `print_ready` are not already available.
2. **Install Preview** using `install_preview` if it is not ready. This step is valid because `preview_ready` is not in the starting stock, and the starting stock includes components that may satisfy prerequisites (e.g., `runtime_ready`, `font_ready`, etc.).
3. **Install Print** using `install_print` if it is not ready. Similar logic applies as for Preview.
4. **Submit** using `submit_installation` once both `preview_ready` and `print_ready` are confirmed as ready in `available_outputs`.

## Cautions
- **Single-Use Installation**: Installing a component that is already ready or with missing prerequisites voids the image. Ensure that `preview_ready` and `print_ready` are not already available before installing.
- **Work Unit Constraints**: Each installation consumes one work unit. Confirm that there are sufficient work units (initially 11, remaining 9 after two installations) to complete the task.
- **Dependency Ambiguity**: While the starting stock includes components like `runtime_ready` and `font_ready`, the exact prerequisites for `preview_ready` and `print_ready` are not explicitly defined. Proceed with caution if dependencies are unclear.
- **Submission Timing**: Submit only when both `preview_ready` and `print_ready` are confirmed as ready. Do not submit prematurely, as this could void the image if components are not fully installed.

Current observations and environment feedback always override this skill.