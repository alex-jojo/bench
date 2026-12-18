# Export and Preview Installation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export (export_ready) and Preview (preview_ready) components with prerequisite validation, using shared installation patterns from retrieved skills.

## Possible Strategies
1. Inspect initial state to confirm available outputs and resources
2. Install required components in dependency-aware sequence
3. Validate prerequisites before installation
4. Submit when both target outputs are ready

## Retrieved Lessons
- Use shared prerequisite validation from component-installation-prerequisite-validation
- Install dependencies in sequence when required (e.g., raster_ready, screen_ready for preview)
- Avoid redundant installations beyond required outputs
- Monitor work units and call limits

## Execution Checklist
1. **Inspect Initial State**: 
   - Confirm available_outputs contains font_ready, glyph_ready, runtime_ready, text_ready
   - Verify work_units (11) and remaining_calls (13)

2. **Install Raster (if missing)**:
   - Check if raster_ready is in available_outputs
   - If missing: install_raster (costs 1 work unit, 1 call)
   - Confirm raster_ready in available_outputs

3. **Install Screen (if missing)**:
   - Check if screen_ready is in available_outputs
   - If missing: install_screen (costs 1 work unit, 1 call)
   - Confirm screen_ready in available_outputs

4. **Install Export**:
   - Check if export_ready is in available_outputs
   - If missing: install_export (costs 1 work unit, 1 call)
   - Confirm export_ready in available_outputs

5. **Install Preview**:
   - Check if preview_ready is in available_outputs
   - If missing: install_preview (costs 1 work unit, 1 call)
   - Confirm preview_ready in available_outputs

6. **Submit Installation**:
   - Verify both export_ready and preview_ready are in available_outputs
   - Use submit_installation (costs 0 work units, 1 call)

## Cautions
- Missing prerequisites (raster_ready, screen_ready) will void the image
- Resource limits: 11 work units available for 4 installations (11-4=7 remaining)
- Remaining calls: 13 total, 4 used for installations + 1 for submission = 5 used (8 remaining)
- Do not install unnecessary components (e.g., layout, pdf, print)
- Always inspect available_outputs before installation
- Submission ends the work order

Current observations and environment feedback always override this skill.