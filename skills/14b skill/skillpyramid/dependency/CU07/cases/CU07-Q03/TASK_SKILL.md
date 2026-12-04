# Print Component Installation Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component (producing `print_ready`) when it is the sole required output and prerequisites are already satisfied, using minimal calls and work units.

## Possible Strategies
Directly install the Print component since it is the sole required output and no explicit dependencies are listed in the task context. Verify through inspection if needed, but proceed with installation given the starting_stock includes glyph_ready and runtime_ready which may satisfy implicit prerequisites.

## Retrieved Lessons
- **component-installation-sequencing-with-prerequisite-validation**: Manages installation sequences with validation, ensuring dependencies are met before proceeding.
- **dependency-cu07-cu07-r13**: Suggests Print installation may require prior components like Runtime, Glyph, Font, Text, Layout, and Raster, but these are not explicitly listed as prerequisites in the tool descriptions.
- **component-installation-sequencing-with-prerequisite-management**: Emphasizes validating dependencies and avoiding redundant installations to prevent image voiding.

## Execution Checklist
1. **Inspect** the current image to confirm `print_ready` is not already present and to verify available resources (work units and calls).
2. **Install Print** component using `install_print` if `print_ready` is missing. This is the only required action to achieve the target output.
3. **Submit** the installation once `print_ready` is confirmed in `available_outputs` without voiding the image.

## Cautions
- Ensure no missing prerequisites for Print installation (e.g., if `install_print` implicitly requires other components not listed in its description).
- Avoid installing components that would void the image (e.g., re-installing `glyph_ready` or `runtime_ready`).
- Respect work unit limitations during installation attempts (only 11 work units available).

Current observations and environment feedback always override this skill.