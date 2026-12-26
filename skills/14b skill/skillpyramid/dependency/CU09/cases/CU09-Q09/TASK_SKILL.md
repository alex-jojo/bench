# Export, Preview, and Print Installation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install missing components (Preview and Print) on a workstation where Export is already present, ensuring all required outputs are ready for submission.

## Possible Strategies
1. Verify starting_stock status using `inspect` to confirm Export is already ready.
2. Install only missing components (Preview and Print) while avoiding redundant operations.
3. Submit when all required outputs (Export, Preview, Print) are ready.

## Retrieved Lessons
- **Component Installation with Prerequisite Dependency Chains**: Emphasizes minimal calls and checking component readiness before installation.
- **Prerequisite Validation for Component Installation**: Highlights the need to verify prerequisites before installing components to avoid irreversible image voiding.
- **Preview Installation Prerequisites**: Suggests that Preview may require additional unlisted prerequisites beyond basic components.

## Execution Checklist
1. **Confirm Export is Ready**: Use `inspect` to verify `export_ready` is in `available_outputs` (already confirmed by starting_stock).
2. **Install Preview if Missing**:
   - Check if `preview_ready` is in `available_outputs`.
   - If missing, install using `install_preview`. 
   - **Cautions**: Ensure no hidden prerequisites are unmet (e.g., Layout or Raster components).
3. **Install Print if Missing**:
   - Check if `print_ready` is in `available_outputs`.
   - If missing, install using `install_print`.
   - **Cautions**: Verify dependencies (e.g., Export) are already satisfied.
4. **Submit When Ready**: Use `submit_installation` only when all required outputs (`export_ready`, `preview_ready`, `print_ready`) are confirmed in `available_outputs`.

## Cautions
- Avoid installing components that are already ready (may void the image).
- Verify no hidden prerequisites exist for Preview/Print installations not mentioned in tool descriptions.
- Prioritize submission when all required outputs are met to minimize calls.
- If installation fails due to missing prerequisites, the image is voided, and the order ends immediately.

Current observations and environment feedback always override this skill.