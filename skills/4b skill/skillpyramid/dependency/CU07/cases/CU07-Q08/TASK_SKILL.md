# Install Export and Print for Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export and Print components to achieve the required outputs for the workstation, leveraging existing pre-supplied components as prerequisites.

## Possible Strategies
1. **Inspect the current state** to confirm Export and Print are not already ready.
2. **Install Export** if not already ready, using the available work units.
3. **Install Print** if not already ready, ensuring all prerequisites (runtime, font, glyph, text, layout, raster) are already installed.
4. **Submit** the installation once both Export and Print are ready.

## Retrieved Lessons
- **Sequential Installation Patterns**: Use the sequence from `dependency-cu07-cu07-r13` for Print, ensuring all prerequisites are met.
- **Component Delegation**: Follow `dependency-cu07-cu07-r02` to install components in order, avoiding redundant installations.

## Execution Checklist
1. **Inspect** the current available_outputs to confirm Export and Print are not ready.
2. **Install Export** using `install_export` if not already ready.
3. **Install Print** using `install_print` if not already ready (prerequisites already met).
4. **Submit** the installation using `submit_installation` once both components are ready.

## Cautions
- **Avoid Installing Already Ready Components**: Check available_outputs before installing to prevent voiding the image.
- **Work Unit Management**: Ensure sufficient work units are available for installations (11 total, 2 used for Export/Print).
- **Prerequisite Validation**: Confirm all required components (runtime, font, glyph, text, layout, raster) are already installed before installing Print.
- **Single-Use Installation**: Do not reinstall components already marked as ready.

Current observations and environment feedback always override this skill.