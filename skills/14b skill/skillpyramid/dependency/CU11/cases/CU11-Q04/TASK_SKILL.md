# Print Installation Dependency Check

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Component installation for a workstation requiring `print_ready` output.

## Possible Strategies
Verify existing components meet Print prerequisites, install Print if needed, and submit when ready. Leverage prior knowledge of dependency chains and resource constraints.

## Retrieved Lessons
- **dependency-cu11-cu11-r13**: Print requires runtime, glyph, font, text, and raster in sequence. These are already present in starting_stock.
- **dependency-cu11-cu11-r08**: Prioritize inspecting available outputs before installing non-essential components, but Print is the target output here.

## Execution Checklist
1. **Inspect** available outputs to confirm starting_stock components (font, glyph, raster, runtime, text) are present and no prior `print_ready` exists.
2. **Install Print** (`install_print`) directly, as prerequisites are met per retrieved skill dependency-cu11-cu11-r13.
3. **Submit** (`submit_installation`) once `print_ready` is achieved.

## Cautions
- Avoid installing Print if dependencies are incomplete (e.g., missing `layout_ready` from other scenarios).
- Do not assume additional prerequisites beyond those explicitly validated by starting_stock and retrieved skills.
- Use `inspect` to confirm state before installing Print if uncertainty remains about prerequisites.

Current observations and environment feedback always override this skill.