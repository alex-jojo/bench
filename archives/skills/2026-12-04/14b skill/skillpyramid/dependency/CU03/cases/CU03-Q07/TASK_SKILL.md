# Export and Print Installation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export and Print components on a workstation with no pre-existing components, ensuring all prerequisites are met and minimizing resource usage

## Possible Strategies
1. Validate installation order using prerequisite checks
2. Install required components in optimal sequence
3. Submit when both export_ready and print_ready are achieved

## Retrieved Lessons
- Use prerequisite-dependency-management to validate component installation order and prevent image voiding
- Export installation may require additional untested dependencies beyond font and glyph (from dependency-cu03-cu03-r02)
- Always verify installation prerequisites through inspection before attempting installations

## Execution Checklist
1. Inspect available_outputs to confirm no pre-existing components
2. Install Export component using install_export tool
3. Install Print component using install_print tool
4. Verify both components are ready in available_outputs
5. Submit installation via submit_installation

## Cautions
- Must avoid installing components that are already present to prevent image voiding
- Must ensure sufficient work units remain for both installations (11 available)
- Must verify installation prerequisites through inspection before attempting installations
- Cannot assume any components are pre-installed (starting_stock is empty)
- With no work units left, installation has no effect

Current observations and environment feedback always override this skill.