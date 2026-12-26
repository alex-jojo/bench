# Preview and Print Installation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Component installation for workstations requiring preview_ready and print_ready outputs when they are not present in the starting stock.

## Possible Strategies
1. Verify that preview_ready and print_ready are not already in available_outputs.
2. Use the install_preview and install_print tools to install the required components.
3. Submit the work image once both outputs are ready.

## Retrieved Lessons
- From **component-installation-prerequisite-management**: Always verify prerequisites before installation to avoid irreversible image voiding. Use `inspect` to check available_outputs and remaining resources.
- From **dependency-cu09-cu09-r06**: Installing components like print_ready may require unlisted prerequisites. Confirm all dependencies are met before installation.

## Execution Checklist
1. **Inspect** the current available_outputs to confirm that preview_ready and print_ready are not already present.
2. **Install Preview**: Use `install_preview` if no prerequisites are missing. This produces preview_ready.
3. **Install Print**: Use `install_print` if no prerequisites are missing. This produces print_ready.
4. **Submit**: Use `submit_installation` when both preview_ready and print_ready are confirmed in available_outputs.

## Cautions
- Installing components with unmet prerequisites voids the work image permanently. Always verify dependencies first.
- The starting_stock includes runtime_ready, font_ready, glyph_ready, layout_ready, and other components, but this does not guarantee that preview_ready and print_ready have no additional prerequisites.
- If installation fails due to missing prerequisites, use `inspect` to identify the gap and address it before retrying.

Current observations and environment feedback always override this skill.