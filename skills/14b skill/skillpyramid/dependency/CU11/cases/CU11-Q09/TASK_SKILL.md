# Targeted Component Installation for Export, Preview, and Print

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the required components (export_ready, preview_ready, print_ready) on a workstation with dependency-aware sequencing and resource constraints.

## Possible Strategies
1. **Inspect** the current state to confirm existing outputs and resources
2. **Install missing components** in dependency-compliant order (if dependencies exist)
3. **Submit** only when all required outputs are confirmed in available_outputs

## Retrieved Lessons
- **Dependency-aware sequencing** from component-installation-prerequisite-management: Always validate prerequisites before installation to avoid irreversible image void
- **Submission-only-on-complete** from system-component-installation-framework: Confirm all required outputs are present before submission
- **Preview installation sequence** from dependency-cu11-cu11-r11: Suggests Preview may require foundational components like runtime, glyph, font, layout, pdf (already present in starting_stock)

## Execution Checklist
1. **Inspect** to confirm current available_outputs and remaining resources
2. **Check for required outputs**:
   - If `preview_ready` is missing, install_preview
   - If `print_ready` is missing, install_print
3. **Verify** all required outputs (export_ready, preview_ready, print_ready) are present in available_outputs
4. **Submit_installation** when all required outputs are confirmed

## Cautions
- Do not reinstall components already present in starting_stock (e.g., export_ready)
- Avoid installing components with unmet prerequisites (risking image void)
- Respect work_units and remaining_calls constraints (11 work units available, 13 remaining calls)
- Do not install components not explicitly requested in required_output

Current observations and environment feedback always override this skill.