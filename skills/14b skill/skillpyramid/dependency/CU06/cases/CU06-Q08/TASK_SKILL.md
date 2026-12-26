# Export and Print Installation with Dependency Check

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the `export_ready` and `print_ready` components on a workstation by validating prerequisites and ensuring minimal calls to complete the work order.

## Possible Strategies
1. Validate prerequisites using dependency chain validation logic (referenced from retrieved skills).
2. Install missing components in sequence if prerequisites are met.
3. Submit when both `export_ready` and `print_ready` are explicitly ready in `available_outputs`.

## Retrieved Lessons
- **validate-and-install-dependency-chain**: Provides core logic for prerequisite validation and sequential installation.
- **dependency-cu06-cu06-r02**: Demonstrates how to install `export_ready` with prerequisite checks.
- **layout-installation-with-dependency-chain**: Shows sequence validation for component installation.

## Execution Checklist
1. **Inspect** the current `available_outputs` to confirm that `export_ready` and `print_ready` are not already present. This step ensures no redundant installations are attempted.
2. **Install Export** using `install_export` if `export_ready` is not in `available_outputs`.
3. **Install Print** using `install_print` if `print_ready` is not in `available_outputs`.
4. **Submit Installation** using `submit_installation` only when both `export_ready` and `print_ready` are explicitly present in `available_outputs`.

## Cautions
- Avoid installing components with unmet prerequisites, as this may void the image.
- Confirm that `starting_stock` components (e.g., `runtime_ready`) are sufficient for `export_ready` and `print_ready` installations.
- Do not reinstall components that are already present in `available_outputs`.
- Submit immediately after achieving both `export_ready` and `print_ready` to prevent unnecessary actions.

Current observations and environment feedback always override this skill.