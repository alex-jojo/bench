# Preview and Print Installation Strategy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components when they are the only missing requirements, using minimal calls and resources.

## Possible Strategies
Install only the explicitly required Preview and Print components in any order, then submit once both are ready. Verify no hidden dependencies exist through inspection before installation.

## Retrieved Lessons
- **component-installation-prerequisite-chain-pattern**: Confirms no additional dependencies beyond starting_stock when target outputs are explicitly required
- **dependency-cu12-cu12-r12**: Highlights need to verify Preview installation prerequisites beyond basic components

## Execution Checklist
1. **Inspect** available_outputs to confirm starting_stock contains font_ready, glyph_ready, runtime_ready
2. **Install Preview** component using `install_preview` if not already ready
3. **Install Print** component using `install_print` if not already ready
4. **Submit** using `submit_installation` only when both preview_ready and print_ready are confirmed in available_outputs

## Cautions
- Do not install unnecessary components like PDF or Layout
- Verify no hidden dependencies exist between Preview/Print and already-installed components through inspection
- Work units (11 available) and remaining calls (13) are sufficient for this minimal installation
- If installation fails, inspect for missing prerequisites before retrying

Current observations and environment feedback always override this skill.