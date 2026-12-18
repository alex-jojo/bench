# Install Export with Prerequisites

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export component after verifying all required prerequisites from the starting_stock and available_outputs.

## Possible Strategies
1. Verify foundational components (font_ready, glyph_ready, runtime_ready, text_ready) from starting_stock
2. Confirm additional prerequisites (e.g., layout_ready) through inspection
3. Install Export component using install_export tool
4. Submit installation when export_ready is confirmed

## Retrieved Lessons
- Use the runtime → glyph → font sequence as foundational verification (from install-runtime-glyph-font-sequence)
- Always inspect available_outputs before installing Export (from dependency-cu11-cu11-r02)
- Track work units and calls to avoid resource exhaustion (from dependency-cu11-cu11-r17)

## Execution Checklist
- [ ] **Inspect available_outputs**: Confirm font_ready, glyph_ready, runtime_ready, text_ready from starting_stock
- [ ] **Check for additional prerequisites**: Verify if layout_ready or other components are required (based on dependency rules)
- [ ] **Install Export**: Execute install_export when all prerequisites are met
- [ ] **Submit Installation**: Use submit_installation once export_ready is confirmed in available_outputs

## Cautions
- Do not install Export if prerequisites like layout_ready are missing
- Verify work_units (minimum 1 unit required for install_export)
- Avoid installing already-ready components to prevent image voidance
- Monitor remaining_calls (maximum 13 calls allowed)
- If install_export fails, recheck available_outputs and install missing components before retrying

Current observations and environment feedback always override this skill.