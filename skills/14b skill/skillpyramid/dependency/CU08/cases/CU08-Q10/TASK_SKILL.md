# Preview Installation Single-Component Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview component (preview_ready) as the sole missing requirement for delivering the workstation, leveraging supplier-locked releases and minimal work unit consumption.

## Possible Strategies
Directly install the Preview component since it is the only missing output required for delivery, following the supplier-locked release mechanism and avoiding unnecessary installations.

## Retrieved Lessons
- **component-installation-hierarchical-dependency-workflow**: General pattern for installing components with dependencies, though not strictly needed here.
- **dependency-cu08-cu08-r04**: Demonstrates how to handle readiness checks for related components (font/glyph/image).
- **component-installation-prerequisite-dependencies**: Suggests verifying dependencies before installation, even if none are explicitly required here.

## Execution Checklist
1. **Inspect** the available_outputs to confirm `preview_ready` is not already present in the starting_stock.
2. **Install Preview** using `install_preview` to produce `preview_ready`, ensuring no prerequisites are missing (based on the task context indicating no dependencies for Preview).
3. **Submit** the work order using `submit_installation` immediately after confirming `preview_ready` is available.

## Cautions
- Ensure no hidden prerequisites exist for Preview installation that are not explicitly documented in the starting_stock inventory.
- Avoid installing unrelated components (e.g., Print, Screen) that could consume work units or risk voiding the image.
- Submit immediately after achieving `preview_ready` to minimize resource use and prevent invalid actions.

Current observations and environment feedback always override this skill.