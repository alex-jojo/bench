# Print Installation Dependency Check

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component (print_ready) when all required dependencies are satisfied, avoiding irreversible image voiding by validating prerequisites through inspection.

## Possible Strategies
1. Use dependency management frameworks to validate prerequisites for Print installation
2. Install Print directly if no missing prerequisites are detected
3. Submit immediately when print_ready is confirmed

## Retrieved Lessons
- **component-installation-dependency-management**: Avoid image voiding by validating dependencies before installation
- **dependency-cu05-cu05-r14**: Print installation requires checking for prerequisite components
- **dependency-cu05-cu05-r05**: Glyph depends on Runtime (already satisfied in starting_stock)

## Execution Checklist
1. **Inspect** available_outputs to confirm glyph_ready and runtime_ready are present (already satisfied in starting_stock)
2. **Install Print** via install_print only if no missing prerequisites are detected
3. **Submit** using submit_installation when print_ready is confirmed in available_outputs

## Cautions
- Must verify no missing prerequisites before installing Print to avoid image voiding
- Assume dependencies are satisfied if starting_stock includes glyph_ready and runtime_ready
- If install_print fails, inspect to identify missing prerequisites before retrying
- Avoid speculative installations of unrelated components like Export without confirmed dependencies

Current observations and environment feedback always override this skill.