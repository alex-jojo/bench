# Preview and Print Installation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components (preview_ready AND print_ready) on a workstation where these outputs are not yet present in the available_outputs.

## Possible Strategies
1. Verify current readiness states using inspect
2. Install Preview if missing (install_preview)
3. Install Print if missing (install_print)
4. Submit when both required outputs are ready

## Retrieved Lessons
- dependency-cu02-cu02-r14: Ensures no redundant installations by checking existing readiness states
- dependency-cu02-cu02-r13: Confirms Print installation sequence requires no additional prerequisites beyond starting_stock
- core-installation-prerequisites: Validates that existing components (font, glyph, etc.) satisfy any implicit dependencies

## Execution Checklist
1. Use inspect to confirm current available_outputs
2. If preview_ready not present:
   - Execute install_preview (costs 1 work unit)
3. If print_ready not present:
   - Execute install_print (costs 1 work unit)
4. Verify both preview_ready and print_ready are present in available_outputs
5. Execute submit_installation (costs 0 work units)

## Cautions
- Avoid installing components that are already ready (would void the image)
- Confirm no work units are exhausted before attempting installations
- Do not install components with unmet prerequisites (not explicitly listed here but per rules)

Current observations and environment feedback always override this skill.