# Install Print with Foundation Components

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component (`print_ready`) after ensuring all foundational dependencies are met, specifically focusing on the missing `font_ready` component when starting stock includes `glyph_ready` and `runtime_ready`.

## Possible Strategies
1. Verify `font_ready` is available via inspection
2. Install `font_ready` if missing
3. Install `print_ready` after foundational components are complete
4. Submit the installation when all required outputs are ready

## Retrieved Lessons
- **install-runtime-glyph-font-sequence**: Requires sequential installation of runtime → glyph → font for foundational readiness
- **dependency-cu11-cu11-r14**: Print installation requires foundational components (runtime, glyph, font) and additional prerequisites (layout, text)
- **dependency-cu11-cu11-r08**: Layout installation must follow the foundational sequence

## Execution Checklist
1. **Inspect available_outputs** to confirm `font_ready` is present
   - If `font_ready` is missing:
     - Use `install_font` to install font (consumes 1 work unit)
2. **Install `print_ready`** using `install_print` (consumes 1 work unit)
3. **Submit installation** via `submit_installation` when all required outputs are available

## Cautions
- Assumes `font_ready` is the only missing component; requires 2 work units (1 for font, 1 for print)
- Installing `print_ready` without `font_ready` will void the image
- Verify all prerequisites are met before submission
- Work units remaining after installation: 11 - 2 = 9
- Remaining calls after installation: 13 - 2 = 11

Current observations and environment feedback always override this skill.