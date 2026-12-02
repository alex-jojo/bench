# Preview Installation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the `preview_ready` component to fulfill the workstation delivery target, ensuring all prerequisites are met before submission.

## Possible Strategies
1. Verify runtime readiness via `inspect` (already present in starting_stock)
2. Confirm presence of required components (font_ready, glyph_ready, text_ready) from starting_stock
3. Install Preview component using `install_preview`
4. Submit completed workstation with `submit_installation`

## Retrieved Lessons
- **Runtime Prerequisite**: Must confirm `runtime_ready` is available (already in starting_stock)
- **Component Dependencies**: Requires `font_ready`, `glyph_ready`, and `text_ready` (all present in starting_stock)
- **Single-Use Installation**: Installing Preview when prerequisites are missing voids the image
- **Resource Management**: Consumes 1 work unit for `install_preview`

## Execution Checklist
1. **Inspect Available Outputs**: 
   - Confirm `runtime_ready` is in `available_outputs` (from starting_stock)
   - Verify `font_ready`, `glyph_ready`, and `text_ready` are present (from starting_stock)
2. **Install Preview Component**: 
   - Execute `install_preview` to produce `preview_ready`
3. **Submit Installation**: 
   - Use `submit_installation` when all required outputs (`preview_ready`) are confirmed

## Cautions
- Installing Preview without required components voids the image
- Do not reinstall existing components (runtime_ready, font_ready, etc.)
- Monitor work_units (11 available) and remaining_calls (13) for resource constraints
- Submission only valid when `preview_ready` is confirmed in `available_outputs`

Current observations and environment feedback always override this skill.