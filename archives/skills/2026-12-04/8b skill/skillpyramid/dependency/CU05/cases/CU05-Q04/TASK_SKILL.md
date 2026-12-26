# Print Installation Workstation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component to achieve print_ready status with minimal calls while ensuring all dependency constraints are met.

## Possible Strategies
1. Verify runtime_ready is already available from starting_stock
2. Directly install print_ready using install_print tool
3. Submit installation once print_ready is confirmed

## Retrieved Lessons
- **dependency-cu05-cu05-r14**: print_ready requires runtime_ready as a prerequisite
- **runtime-installation**: runtime_ready is foundational for multiple components
- **dependency-cu05-cu05-r05**: runtime_ready must be installed before glyph_ready (confirmed already satisfied)

## Execution Checklist
1. **Inspect available_outputs** to confirm runtime_ready is present (from starting_stock)
2. **Install print_ready** using install_print tool
3. **Submit installation** via submit_installation when print_ready is confirmed

## Cautions
- Do not install unnecessary components (e.g., export, layout, etc.)
- Verify runtime_ready is present before proceeding
- Ensure no missing prerequisites for print_ready (confirmed via starting_stock)
- Use remaining work_units efficiently (1 work unit required for install_print)

Current observations and environment feedback always override this skill.