# Preview and Print Installation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components to meet the target requirements, leveraging existing font, glyph, and runtime components to minimize redundant installations.

## Possible Strategies
1. Verify missing components (text, layout) required for Print
2. Install Text component to satisfy layout dependency
3. Install Layout component to satisfy print dependency
4. Install Preview and Print components directly
5. Submit installation when both outputs are ready

## Retrieved Lessons
- Use the runtime-glyph-font-text-installation sequence to ensure text readiness when needed
- Install Print only after layout is ready (dependency-cu08-cu08-r14)
- Directly install required outputs when dependencies are met (dependency-cu08-cu08-r11)

## Execution Checklist
1. **Check text readiness**: 
   - If `text_ready` is not in `available_outputs`, install it via `install_text`
2. **Install layout**:
   - Execute `install_layout` after confirming `text_ready` is available
3. **Install print**:
   - Execute `install_print` after confirming `layout_ready` is available
4. **Install preview**:
   - Execute `install_preview` directly as it has no explicit dependencies
5. **Submit installation**:
   - Execute `submit_installation` only when both `preview_ready` and `print_ready` are in `available_outputs`

## Cautions
- Installing duplicate components voids the image
- Work units are limited (11 available)
- Must install prerequisites before required outputs
- Verify `text_ready` is available before installing layout
- Confirm `layout_ready` is available before installing print
Current observations and environment feedback always override this skill.