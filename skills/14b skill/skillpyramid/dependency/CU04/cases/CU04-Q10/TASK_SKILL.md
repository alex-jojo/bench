# Preview Installation Sequence Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Component installation for workstation delivery requiring preview_ready output

## Possible Strategies
Verify starting_stock completeness, install missing Preview component, submit when ready using dependency chain validation

## Retrieved Lessons
- dependency-cu04-cu04-r12: Preview installation requires prerequisite validation through shared dependency chain process
- dependency-chain-installation-process: Core logic for sequential installation with prerequisite validation

## Execution Checklist
1. Use `inspect` to verify available_outputs contains: 
   - runtime_ready 
   - glyph_ready 
   - font_ready 
   - text_ready 
   - layout_ready 
   - pdf_ready 
   - export_ready

2. Confirm no existing preview_ready in available_outputs

3. Execute `install_preview` to produce preview_ready (only if prerequisites are confirmed)

4. Verify work_units > 0 before installation attempt

5. Submit via `submit_installation` only when preview_ready is explicitly available in available_outputs

## Cautions
- Never install preview_ready without confirming layout_ready is present
- Submit only when preview_ready is explicitly available
- Avoid redundant installations of already-ready components
- Respect single-use installation constraints
- Monitor work_units consumption (current limit: 11 units available)

Current observations and environment feedback always override this skill.