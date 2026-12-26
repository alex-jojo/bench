# Preview and Print Installation with Runtime Prerequisites

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Component installation for workstations requiring Preview and Print outputs, with runtime dependencies already satisfied

## Possible Strategies
Verify runtime dependencies are met, install Preview and Print components in optimal order, then submit when both are ready. Reuse existing components from starting_stock to avoid redundant installations.

## Retrieved Lessons
- sequential-component-installation-with-runtime-prerequisites: Emphasizes checking runtime dependencies before installation
- component-installation-prerequisite-sequence: Highlights need to verify component readiness before installation
- dependency-cu03-cu03-r16: Warns against installing components with missing prerequisites

## Execution Checklist
1. **Inspect** available_outputs to confirm existing components (font_ready, glyph_ready, raster_ready, runtime_ready, screen_ready) are present and no conflicting installations have occurred
2. **Install Preview** using install_preview tool (consumes 1 work unit)
3. **Install Print** using install_print tool (consumes 1 work unit)
4. **Submit** when both preview_ready and print_ready appear in available_outputs using submit_installation

## Cautions
- Avoid installing components not explicitly required for the target output (preview_ready and print_ready)
- Ensure no missing prerequisites for Preview/Print installation - inspect available_outputs before each installation step
- Respect work unit limitations (11 available units) and remaining calls (13) to avoid exhausting resources
- Do not install components that are already ready to prevent image voiding
- If installation fails, inspect available_outputs and episode_completed_operations to identify missing prerequisites

Current observations and environment feedback always override this skill.