# Preview and Print Installation Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install missing Preview and Print components for a workstation when they are not present in starting_stock, adhering to component dependencies and resource constraints.

## Possible Strategies
1. Install Preview and Print components in any order since they are not listed as dependent on each other in tool definitions
2. Verify components are not already present in starting_stock before installation
3. Submit immediately after both required outputs are confirmed

## Retrieved Lessons
- From dependency-cu09-cu09-r08: Submit immediately after required output is ready to avoid unnecessary work-unit expenditure
- From sequential-component-installation-pattern: Verify prerequisites through inspection before installation, even if not explicitly documented

## Execution Checklist
1. [Inspect] Confirm preview_ready and print_ready are not in available_outputs
2. [Install Preview] Use install_preview tool (consumes 1 work unit, 1 call)
3. [Install Print] Use install_print tool (consumes 1 work unit, 1 call)
4. [Submit] Use submit_installation when both preview_ready and print_ready are in available_outputs

## Cautions
- Do not install components already present in starting_stock (font_ready, glyph_ready, layout_ready, etc.)
- Installation is irreversible and will void the image if done incorrectly
- Always confirm required outputs are ready before submission
- Avoid installing extraneous components not required for the target output

Current observations and environment feedback always override this skill.