# Preview Installation Optimization

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview component (preview_ready) as the final missing requirement for workstation readiness, leveraging existing pre-installed dependencies.

## Possible Strategies
Direct installation of Preview component since it is the only missing output required for the target, with no additional prerequisites indicated in the tool description.

## Retrieved Lessons
- **dependency-cu03-cu03-r16**: Prerequisite validation patterns for image components show that components like Preview likely have no additional dependencies when core components (font, glyph, layout, text) are already present.
- **dependency-cu03-cu03-r02**: Export installation dependency analysis methodology confirms that when core dependencies are satisfied, single-component installation is valid.

## Execution Checklist
1. Use `inspect` to confirm current available_outputs and remaining work_units
2. Execute `install_preview` to produce preview_ready
3. Verify preview_ready appears in available_outputs
4. Execute `submit_installation` when all required outputs are confirmed

## Cautions
- Ensure no hidden prerequisites exist for Preview installation (though tool description indicates none)
- Verify work_units are sufficient before installation (current work_units: 11)
- Avoid installing components already present in starting_stock (export, font, glyph, layout, pdf, runtime, text are already installed)

Current observations and environment feedback always override this skill.