# Print Installation Dependency Check

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component (print_ready) by validating dependencies and using minimal calls, given preloaded runtime and related components.

## Possible Strategies
1. Validate dependencies via inspection before installation
2. Directly install Print component if prerequisites are already satisfied
3. Submit immediately when print_ready is confirmed

## Retrieved Lessons
- From component-installation-dependency-management: Always validate dependencies before installation to avoid image voiding
- From dependency-cu05-cu05-r14: Print installation may not require Export component, and can be done directly if prerequisites are met
- From dependency-cu05-cu05-r13: Runtime is foundational, and intermediate components (glyph, font, text, raster) likely provide prerequisites for Print

## Execution Checklist
1. Use `inspect` to confirm current available_outputs contains:
   - runtime_ready (already present in starting_stock)
   - glyph_ready (already present)
   - font_ready (already present)
   - text_ready (already present)
   - raster_ready (already present)
2. If all prerequisites are confirmed, execute `install_print` to produce print_ready
3. After installation, use `inspect` to verify print_ready is in available_outputs
4. When print_ready is confirmed, execute `submit_installation` to complete the work order

## Cautions
- Never install Print without first validating all prerequisites via inspection
- Avoid speculative installations of unrelated components (e.g., Export) that are not required for print_ready
- If any prerequisite is missing, installation will void the image - always check via inspection first
- Use minimal calls: only install_print is needed if prerequisites are already satisfied

Current observations and environment feedback always override this skill.