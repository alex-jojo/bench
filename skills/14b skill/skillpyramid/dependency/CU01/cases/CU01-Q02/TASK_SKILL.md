# Export Installation with Prerequisites

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export component (export_ready) as the sole required output when other foundational components are already present in the starting_stock.

## Possible Strategies
Install Export directly since it is the only missing output and no dependencies are indicated in the current context. Reuse existing components (font_ready, glyph_ready, runtime_ready, text_ready) without unnecessary installations.

## Retrieved Lessons
- **component-installation-with-dependency-chain**: Suggests verifying dependencies, but no explicit dependencies for Export are indicated in this context.
- **dependency-cu01-cu01-r01**: Shows a historical pattern where Export required Runtime, Glyph, Font, Text, Layout, and PDF, but this task's starting_stock lacks Layout and PDF. However, the current task explicitly targets only export_ready, implying these may not be required here.
- **dependency-cu01-cu01-r20**: Demonstrates handling of pre-existing outputs like font_ready and text_ready without requiring additional steps.

## Execution Checklist
1. **Inspect** the work image to confirm available_outputs matches starting_stock (font_ready, glyph_ready, runtime_ready, text_ready) and that export_ready is not already present.
2. **Install Export** using `install_export` if it is not already ready. This is the only required action for the target output.
3. **Submit** immediately after confirming export_ready is present via inspection. Do not install unrelated components like PDF or Layout, as they are not required for this task.

## Cautions
- Installing Export when it is already ready will void the image. Always verify export_ready is not already present before attempting installation.
- Avoid installing components like PDF or Layout unless explicitly required, as they may introduce unmet dependencies and consume unnecessary work units.
- Ensure starting_stock matches available_outputs before proceeding. If Layout or PDF are unexpectedly required, this skill may need revision based on environment feedback.

Current observations and environment feedback always override this skill.