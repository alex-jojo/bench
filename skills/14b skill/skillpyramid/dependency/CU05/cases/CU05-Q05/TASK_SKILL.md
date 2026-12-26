# Preview and Print Installation with Dependency Check

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Component installation with dependency validation for achieving preview_ready AND print_ready outputs in a constrained resource environment.

## Possible Strategies
1. Use inspection to validate current state and identify missing prerequisites
2. Install required components in dependency-compliant order
3. Verify readiness of all required outputs before submission

## Retrieved Lessons
- Always validate prerequisites before installation to avoid image voiding (component-installation-dependency-management)
- Use sequential validation to minimize risks (systematic-component-installation-dependency-management)
- Direct installation of Print may be possible if prerequisites are met (dependency-cu05-cu05-r14)
- Runtime is often a foundational prerequisite for other components (dependency-cu05-cu05-r05)

## Execution Checklist
1. **Inspect** current available_outputs to confirm starting_stock validity
2. **Install Preview** component via install_preview if not already present
3. **Install Print** component via install_print if not already present
4. **Verify** both preview_ready AND print_ready are in available_outputs
5. **Submit** using submit_installation when both required outputs are ready

## Cautions
- Never install components with unmet prerequisites (may void image)
- Confirm work_units availability before installation attempts
- Starting_stock components (font_ready, glyph_ready, runtime_ready) may be prerequisites for other components
- Submit only when both required outputs are explicitly ready
- If inspection reveals missing dependencies, install them first before target components

Current observations and environment feedback always override this skill.