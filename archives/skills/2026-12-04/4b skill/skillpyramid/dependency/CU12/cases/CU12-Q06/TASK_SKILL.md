# Install Export, Preview, and Print

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export, Preview, and Print components to meet the required outputs, ensuring no prerequisites are missing and all installations are valid.

## Possible Strategies
Install the missing components in any order, as no explicit dependencies are specified. Use the dependency-chain-execution-framework to ensure installations are valid and ordered correctly.

## Retrieved Lessons
- Use the dependency-chain-execution-framework to ensure installations follow the correct order and prerequisites.
- Leverage component-installation-dependency-chain for minimal calls and efficient installation.
- Verify starting_stock against available_outputs to avoid installing already-ready components.

## Execution Checklist
1. **Inspect**: Use `inspect` to confirm `export_ready`, `preview_ready`, and `print_ready` are not already present in `available_outputs`.
2. **Install Export**: Use `install_export` if `export_ready` is not present. This installs the Export component and produces `export_ready`.
3. **Install Preview**: Use `install_preview` if `preview_ready` is not present. This installs the Preview component and produces `preview_ready`.
4. **Install Print**: Use `install_print` if `print_ready` is not present. This installs the Print component and produces `print_ready`.
5. **Submit**: Once all three required outputs are confirmed as ready, use `submit_installation` to finalize the task.

## Cautions
- **Prerequisites**: Ensure no prerequisites are missing before installing any component. Installing with missing prerequisites voids the image.
- **Work Units**: Monitor remaining work units to avoid exceeding the limit (11 initially, 8 remaining after three installations).
- **Order**: While no dependencies are specified, follow the dependency-chain-execution-framework to maintain a valid installation sequence.
- **Submission**: Submit only when all required outputs (`export_ready`, `preview_ready`, `print_ready`) are confirmed as ready.