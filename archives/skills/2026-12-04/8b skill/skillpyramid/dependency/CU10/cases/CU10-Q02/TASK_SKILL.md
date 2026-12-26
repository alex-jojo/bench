# Export Installation Dependency Chain

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install required components in dependency order to achieve export_ready and submit the workstation within resource constraints.

## Possible Strategies
1. Verify starting stock components (font_ready, glyph_ready, runtime_ready, text_ready) via inspection
2. Install missing dependencies in sequence: raster_ready → pdf_ready → export_ready
3. Submit installation when all required outputs are ready

## Retrieved Lessons
- **Prerequisite Validation**: Always inspect available outputs before installation (dependency-cu10-cu10-r18)
- **Dependency Order**: Export requires raster and pdf components in addition to starting stock (dependency-cu10-cu10-r01)
- **Resource Management**: Track work units (11 available) and remaining calls (13) to avoid exceeding limits

## Execution Checklist
1. **Inspect Initial State**: 
   - Confirm font_ready, glyph_ready, runtime_ready, text_ready are available
   - Verify work_units = 11 and remaining_calls = 13

2. **Install Raster Component**:
   - Execute: install_raster
   - Check: raster_ready is added to available_outputs
   - Resource Impact: work_units decreases by 1 (remaining: 10)

3. **Install PDF Component**:
   - Execute: install_pdf
   - Check: pdf_ready is added to available_outputs
   - Resource Impact: work_units decreases by 1 (remaining: 9)

4. **Install Export Component**:
   - Execute: install_export
   - Check: export_ready is added to available_outputs
   - Resource Impact: work_units decreases by 1 (remaining: 8)

5. **Submit Installation**:
   - Execute: submit_installation
   - Verify: export_ready is in available_outputs and all required outputs are met

## Cautions
- **Prerequisite Failures**: Installing missing dependencies (e.g., raster_ready) will void the image
- **Work Unit Limits**: 3 installations will consume 3 work units, leaving 8 remaining
- **Call Limits**: 4 actions (3 installs + submit) will use 4 of 13 remaining calls
- **Dependency Conflicts**: If any component fails to install, restart from the last successful state