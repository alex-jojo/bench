# Install Missing Components for Export, Preview, and Print

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install missing components (Preview and Print) to achieve the required output of Export, Preview, and Print readiness when Export is already available in starting_stock.

## Possible Strategies
1. **Verify Availability**: Confirm that Preview and Print are not already present in available_outputs.
2. **Install Missing Components**: Use install_preview and install_print to fulfill the required outputs, ensuring no unnecessary installations.
3. **Submit Immediately**: Trigger submit_installation once all required outputs (export_ready, preview_ready, print_ready) are confirmed in available_outputs.

## Retrieved Lessons
- **Sequential Prerequisite Fulfillment**: From *sequential-prerequisite-fulfillment-and-immediate-submission-for-component-installation*, ensure dependencies for Preview and Print are met before installation. While explicit dependencies are not listed, observed failures suggest verifying prerequisites like layout_ready (already present) and export_ready (already present).
- **Dependency Inference for Preview**: From *dependency-cu06-cu06-r08*, Preview installation may require unmet prerequisites (e.g., export_ready or layout_ready). Since both are already present in starting_stock, Preview can be safely installed.
- **Print Installation Risks**: From *dependency-cu06-cu06-r06*, Print installation may fail due to unmet prerequisites (e.g., layout_ready, export_ready). Since layout_ready and export_ready are present, Print can be installed directly.

## Execution Checklist
1. **Inspect Available Outputs**: Use `inspect` to confirm that preview_ready and print_ready are not already present.
2. **Install Preview**: Execute `install_preview` to produce preview_ready. This is safe as layout_ready and export_ready are already present.
3. **Install Print**: Execute `install_print` to produce print_ready. Ensure no unmet prerequisites (e.g., layout_ready is already present).
4. **Submit Immediately**: Use `submit_installation` once all required outputs (export_ready, preview_ready, print_ready) are confirmed in available_outputs.

## Cautions
- **Avoid Redundant Installations**: Do not reinstall export_ready, as it is already present in starting_stock.
- **Verify Prerequisites**: If Preview or Print installation fails, inspect the error and confirm all prerequisites (e.g., export_ready, layout_ready) are met.
- **Submit Only When Ready**: Ensure all three required outputs (export, preview, print) are explicitly ready before submission to avoid invalid actions.

Current observations and environment feedback always override this skill.