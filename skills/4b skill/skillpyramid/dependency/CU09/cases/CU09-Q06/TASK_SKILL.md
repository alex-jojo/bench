# Install Export, Preview, and Print

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export, Preview, and Print components to achieve the required outputs `export_ready`, `preview_ready`, and `print_ready`.

## Possible Strategies
1. Use sequential installation to ensure all components are installed in the correct order.
2. Verify that each component is installed and ready before proceeding to the next.
3. Submit the work order once all required outputs are confirmed.

## Retrieved Lessons
- **sequential-component-installation**: Installs components in a specific order to meet dependencies.
- **dependency-cu09-cu09-r02**: Ensures components are installed in a required sequence (e.g., runtime → glyph → font → export).

## Execution Checklist
1. **Inspect the current state** to confirm `export_ready`, `preview_ready`, and `print_ready` are not already available.
2. **Install the Export component** using `install_export` to produce `export_ready`.
3. **Install the Preview component** using `install_preview` to produce `preview_ready`.
4. **Install the Print component** using `install_print` to produce `print_ready`.
5. **Verify** that all three components are now ready in `available_outputs`.
6. **Submit the work order** using `submit_installation` when all required outputs are confirmed.

## Cautions
- **Check release_candidates** and **work_units** before installation to avoid voiding the image.
- **Do not install components** that are already ready, as this will void the image.
- **Install only missing components** needed for the required outputs.
- **Submit only when all required outputs are ready** to avoid invalid submissions.
- If any installation fails due to missing prerequisites, investigate and resolve before proceeding.