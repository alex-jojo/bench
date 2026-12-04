# Preview and Print Installation Chain

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver the workstation with Preview and Print ready for use by installing required components using minimal resources.

## Possible Strategies
Install Preview and Print components in sequence, leveraging the already-present runtime-glyph-font foundation. Verify all prerequisites before installation to avoid voiding the image.

## Retrieved Lessons
- The runtime-glyph-font-text-chain confirms foundational dependencies are already satisfied (runtime, glyph, font).
- dependency-cu05-cu05-r14 indicates Print installation builds on the same base dependencies.
- dependency-cu05-cu05-r11 suggests Preview installation can proceed with existing base but may require additional components.

## Execution Checklist
1. **Inspect** available outputs to confirm runtime_ready, glyph_ready, font_ready are present (from starting_stock).
2. **Install text_ready** if missing (via install_text) to complete the foundational dependency chain.
3. **Install preview_ready** using install_preview.
4. **Install print_ready** using install_print.
5. **Submit_installation** when both preview_ready and print_ready are confirmed.

## Cautions
- Do not install components with missing prerequisites (e.g., text_ready before Preview/Print).
- Ensure work units are sufficient for all installations (11 available units should be adequate).
- Avoid redundant installations by reusing already-present components (font_ready, glyph_ready, runtime_ready).

Current observations and environment feedback always override this skill.