# Export Installation Dependency Check

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Single-component installation for workstations requiring export_ready output

## Possible Strategies
1. Verify starting_stock contains all prerequisites (font_ready, glyph_ready, runtime_ready, text_ready)
2. Directly install Export component since no explicit prerequisites are documented
3. Submit immediately after successful Export installation

## Retrieved Lessons
- From "component-installation-with-dependency-chain-validation": Always validate prerequisites through inspection before installation
- From "dependency-cu11-cu11-r06": Confirm existing components are ready before proceeding
- From "dependency-cu11-cu11-r17": Follow validated sequences for workstation delivery

## Execution Checklist
1. Use `inspect` to confirm available_outputs contains font_ready, glyph_ready, runtime_ready, text_ready from starting_stock
2. Verify work_units ≥ 1 (current value: 11)
3. Execute `install_export` to produce export_ready
4. Use `submit_installation` when export_ready appears in available_outputs

## Cautions
- Do not assume dependencies not explicitly stated in the context
- Verify work_units availability before installation
- Avoid installing components not required for export_ready
- Never reinstall components already present in starting_stock

Current observations and environment feedback always override this skill.