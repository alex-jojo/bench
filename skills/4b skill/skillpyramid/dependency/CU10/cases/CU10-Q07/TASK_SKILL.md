# Install Export and Print for Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Print components in the correct order to achieve the target outputs `export_ready` and `print_ready`, ensuring no prerequisites are missing and work units are used efficiently.

## Possible Strategies
1. Install the Export component first, as it is a foundational output for the workstation.
2. Install the Print component next, as it is required for the final delivery.
3. Submit the work image once both components are confirmed as ready.

## Retrieved Lessons
- **sequential-component-installation-with-dependency-checks**: Ensures components are installed in the correct order with dependency validation.
- **installation-sequence-pattern**: Provides a standardized workflow for installing components in sequence.

## Execution Checklist
1. [inspect] Verify that no components (export_ready or print_ready) are already available in the current image.
2. [install_export] Install the Export component to produce `export_ready`.
3. [install_print] Install the Print component to produce `print_ready`.
4. [inspect] Confirm both `export_ready` and `print_ready` are present in available_outputs.
5. [submit_installation] Submit the work image when both target outputs are ready.

## Cautions
- Only install components that are not already ready to avoid voiding the image.
- Monitor work_units to ensure sufficient resources for both installations.
- Do not reorder installations if dependencies exist (though no dependencies are implied here).
- Submit only when both required outputs are explicitly present in available_outputs.