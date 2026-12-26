# Export, Preview, and Print Installation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Component installation for a workstation requiring Export, Preview, and Print outputs when font, glyph, and runtime are already available.

## Possible Strategies
Install Export, Preview, and Print components in any order since no dependencies are explicitly listed for these components. Reuse existing outputs (font, glyph, runtime) to avoid redundant work. Submit only when all three required outputs are confirmed ready.

## Retrieved Lessons
- **component-installation-with-dependency-chain**: General pattern for installing components with prerequisites, emphasizing inspection and validation before installation.
- **dependency-cu01-cu01-r01**: Confirms that Export, Preview, and Print can be installed directly when font, glyph, and runtime are present (no additional dependencies required for these specific outputs).
- **dependency-cu01-cu01-r14**: Confirms Print installation is standalone when runtime is present.

## Execution Checklist
1. **Inspect** the work image to confirm starting_stock contains font_ready, glyph_ready, and runtime_ready.
2. **Install Export** if not already ready (`export_ready` missing).
3. **Install Preview** if not already ready (`preview_ready` missing).
4. **Install Print** if not already ready (`print_ready` missing).
5. **Submit** when all three required outputs (`export_ready`, `preview_ready`, `print_ready`) are confirmed in available_outputs.

## Cautions
- Do not install components that are already ready (e.g., re-installing font_ready would void the image).
- Do not assume dependencies exist between Export, Preview, and Print unless explicitly stated in tool descriptions or observed failures.
- Submit only when all three required outputs are explicitly confirmed in available_outputs.
- If any installation fails or voids the image, inspect immediately to identify the cause (e.g., missing prerequisites not accounted for in this skill).

Current observations and environment feedback always override this skill.