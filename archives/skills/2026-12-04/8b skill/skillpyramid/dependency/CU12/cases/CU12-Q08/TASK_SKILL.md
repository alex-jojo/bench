# Install Export and Print Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Print components to meet the required outputs (`export_ready` and `print_ready`) while validating prerequisites and ensuring submission only when both are ready.

## Possible Strategies
1. **Initial Inspection**: Confirm available outputs and resources using `inspect` to ensure `export_ready` and `print_ready` are not already present.
2. **Prerequisite Validation**: Verify that no missing prerequisites exist for `install_export` or `install_print` (no dependencies required for these components).
3. **Component Installation**: Install `install_export` and `install_print` to produce `export_ready` and `print_ready`.
4. **Submission**: Call `submit_installation` only when both required outputs are explicitly in `available_outputs`.

## Retrieved Lessons
- **Print Installation**: Directly install `install_print` to produce `print_ready` (no dependencies required, as confirmed by `dependency-cu12-cu12-r13`).
- **Dependency Checks**: Use `inspect` to validate prerequisites before installation (no prerequisites for Export or Print, as per `component-installation-dependency-verification`).
- **Failure Prevention**: Avoid redundant installations or missing prerequisites to prevent image voidance (as outlined in `install-component-with-dependency-verification`).

## Execution Checklist
- **Step 1**: `inspect` to confirm `export_ready` and `print_ready` are not in `available_outputs` and resources are sufficient (11 work units, 13 calls).
- **Step 2**: Install `install_export` if `export_ready` is missing.
- **Step 3**: Install `install_print` if `print_ready` is missing.
- **Step 4**: `submit_installation` only when both `export_ready` and `print_ready` are in `available_outputs`.

## Cautions
- **Work Unit Limits**: Installing both components consumes 2 work units (11 available, leaving 9).
- **Call Limits**: 13 remaining calls allow for installation and submission without exceeding limits.
- **Irreversible Failures**: Installing `export` or `print` with missing prerequisites (none required) will void the image. Ensure no prerequisites are missing.
- **Submission Validity**: Submit only when both required outputs are explicitly available to avoid invalid submissions.

Current observations and environment feedback always override this skill.