# Preview Installation Dependency Check

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview component (preview_ready) when it is the only missing required output, leveraging existing components in starting_stock.

## Possible Strategies
1. Verify if preview_ready is already present in available_outputs
2. Install Preview directly since no dependencies are explicitly listed in tool definitions
3. Submit when preview_ready is confirmed in available_outputs

## Retrieved Lessons
- From prerequisite-validation-sequential-dependency-management: Always validate no missing dependencies before installation
- From component-installation-prerequisite-management: Use shared validation process for dependency resolution
- From dependency-cu08-cu08-r06: Check component dependencies explicitly when installing new components

## Execution Checklist
1. [inspect] Confirm current available_outputs and remaining resources
2. If preview_ready is not present:
   a. [install_preview] Install the Preview component
   b. Verify work_units > 0 before installation
3. After installation, [inspect] to confirm preview_ready is in available_outputs
4. [submit_installation] when preview_ready is explicitly listed in available_outputs

## Cautions
- Ensure no unlisted prerequisites for Preview (tool definitions show no explicit dependencies)
- Avoid installing if dependencies are missing (though none are explicitly required)
- Verify work_units availability before installation (11 units available in this case)
- Do not install redundant components that do not contribute to required_output

Current observations and environment feedback always override this skill.