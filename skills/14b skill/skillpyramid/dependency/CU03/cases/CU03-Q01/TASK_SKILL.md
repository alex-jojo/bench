# Export and Preview Installation Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Component installation for workstations requiring export_ready and preview_ready outputs, leveraging pre-existing runtime and text components.

## Possible Strategies
Follow the sequential installation pattern for required outputs, reusing existing components and avoiding unnecessary installations. Verify component readiness through inspection before installation.

## Retrieved Lessons
- **sequential-component-installation-with-runtime-prerequisites**: Highlights need to check for implicit dependencies even when not explicitly stated
- **component-installation-prerequisite-sequence**: Suggests verifying component readiness before installation
- **dependency-cu03-cu03-r14**: Reinforces checking starting_stock for pre-existing components and avoiding extraneous installations

## Execution Checklist
1. **Inspect** available_outputs to confirm current state (font_ready, glyph_ready, runtime_ready, text_ready are already present)
2. **Install Export** if not already ready (using install_export)
3. **Install Preview** if not already ready (using install_preview)
4. **Submit** when both export_ready and preview_ready are confirmed in available_outputs

## Cautions
- Do not assume dependencies between Export/Preview and other components unless explicitly stated in the task context
- Verify installation order if work units are constrained (though this task has sufficient resources)
- Avoid installing components that are already ready (as this would void the image)
- Be aware that Preview installation may have untested prerequisites not documented in this task context

Current observations and environment feedback always override this skill.