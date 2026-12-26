# Print Component Installation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component (print_ready) on a workstation when glyph and runtime components are already present in the starting stock.

## Possible Strategies
1. Use dependency-aware sequencing from component-installation-prerequisite-management to confirm no missing prerequisites for Print
2. Follow dependency-cu11-cu11-r06's validation that glyph and runtime are sufficient prerequisites for Print installation
3. Minimize calls by installing only the required Print component

## Retrieved Lessons
- From component-installation-prerequisite-management: Always validate dependencies before installation to avoid irreversible image void
- From dependency-cu11-cu11-r06: Confirmed glyph and runtime are valid prerequisites for Print when no other components are installed

## Execution Checklist
1. **Inspect** available_outputs to confirm glyph_ready and runtime_ready are present
2. **Install Print** component using install_print action (only if no prerequisites are missing)
3. **Submit** using submit_installation when print_ready appears in available_outputs

## Cautions
- Do not install unrelated components like export or layout which may have untested dependencies
- Verify print_ready is explicitly available before submission
- Respect work unit limits (11 units available) and remaining calls (13) to avoid resource exhaustion
- If install_print fails, check for unmet prerequisites not identified in current observations

Current observations and environment feedback always override this skill.