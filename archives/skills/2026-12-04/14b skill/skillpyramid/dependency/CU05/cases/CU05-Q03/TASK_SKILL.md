# Print Installation with Base Dependency Chain

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component (`print_ready`) by verifying the preexisting base dependencies (Runtime and Glyph) and completing any missing prerequisites in the dependency chain.

## Possible Strategies
1. Confirm that Runtime and Glyph are already available in `starting_stock`.
2. Install any missing dependencies in the base chain (Font, Text) if not already present.
3. Install Print once all prerequisites are satisfied.
4. Submit when `print_ready` is achieved.

## Retrieved Lessons
- **runtime-glyph-font-text-chain**: Establishes that Runtime → Glyph → Font → Text is a foundational dependency chain required for higher-level components like Print.
- **dependency-cu05-cu05-r14**: Demonstrates that Print installation requires the base chain (Runtime, Glyph, Font, Text) and should reuse verified dependencies to avoid redundant work.

## Execution Checklist
1. **Inspect** the current `available_outputs` to confirm presence of `runtime_ready` and `glyph_ready` from `starting_stock`.
2. If `font_ready` is missing, **install_font** to produce it.
3. If `text_ready` is missing, **install_text** to produce it.
4. Once Font and Text are confirmed, **install_print** to produce `print_ready`.
5. **Submit_installation** when `print_ready` is confirmed in `available_outputs`.

## Cautions
- Ensure Font and Text are installed in sequence before attempting Print installation to avoid irreversible image voiding.
- Do not assume all prerequisites are met based solely on `starting_stock`; always verify via `inspect`.
- Avoid redundant installations by reusing `runtime_ready` and `glyph_ready` from `starting_stock` if already present.

Current observations and environment feedback always override this skill.