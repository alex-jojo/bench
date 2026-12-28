# Install Preview and Print with Dependencies

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview and Print components with their required dependencies to achieve `preview_ready` and `print_ready`, leveraging sequential installation patterns and dependency checks.

## Possible Strategies
1. **Inspect** the current available outputs to identify missing components (Layout, Screen).
2. **Install Layout** and **Screen** if not already present.
3. **Install Preview** after confirming all prerequisites (Runtime, Glyph, Font, Layout, Screen) are installed.
4. **Install Print** after confirming all prerequisites (Runtime, Glyph, Font, Layout, Screen) are installed.
5. **Submit** when both `preview_ready` and `print_ready` are achieved.

## Retrieved Lessons
- **dependency-cu10-cu10-r12**: Use sequential installation patterns to ensure dependencies for `preview_ready` (Runtime, Glyph, Font, Layout, Screen).
- **dependency-cu10-cu10-r13**: Delegate sequential installation to a reusable pattern for `print_ready`, ensuring dependencies are met.
- **dependency-cu10-cu10-r08**: Validate prerequisites before installation to avoid voiding the image.

## Execution Checklist
1. [inspect] Check available_outputs to confirm Layout and Screen are missing.
2. [install_layout] Install Layout if not already present.
3. [install_screen] Install Screen if not already present.
4. [install_preview] Install Preview after confirming all prerequisites (Runtime, Glyph, Font, Layout, Screen) are installed.
5. [install_print] Install Print after confirming all prerequisites (Runtime, Glyph, Font, Layout, Screen) are installed.
6. [submit_installation] Submit when both `preview_ready` and `print_ready` are present in available_outputs.

## Cautions
- **Missing prerequisites**: Installing a component with missing prerequisites voids the image and ends the order. Always verify dependencies before installation.
- **Single-use installations**: Installing already installed components is invalid and voids the image.
- **Work unit constraints**: Ensure sufficient work units are available for each installation step.
- **Submit only when ready**: Submit only after both `preview_ready` and `print_ready` are confirmed in available_outputs.

Current observations and environment feedback always override this skill.