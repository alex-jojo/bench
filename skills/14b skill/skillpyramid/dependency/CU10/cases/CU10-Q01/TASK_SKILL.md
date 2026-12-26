# Export and Preview Installation Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export and Preview components on a workstation with minimal calls, given that font, glyph, runtime, and text are already present in the starting stock.

## Possible Strategies
1. Verify prerequisites via inspection to confirm export_ready and preview_ready are not already present.
2. Install Export component, ensuring no missing prerequisites.
3. Install Preview component, ensuring no missing prerequisites.
4. Submit when both required outputs are ready.

## Retrieved Lessons
- **Prerequisite Dependency Verification for Component Installation** (dependency-cu10-cu10-r06): Always verify that all prerequisites for a component are met before installation to avoid voiding the image.
- **Submit Immediately Upon Required Output Completion** (dependency-cu10-cu10-r08): Submit as soon as all required outputs are confirmed to minimize unnecessary installations and resource consumption.

## Execution Checklist
1. **Inspect** the current available_outputs to confirm that export_ready and preview_ready are not already present. This ensures no redundant installations.
2. **Install Export** using `install_export` if export_ready is not present. Ensure that all prerequisites for Export are met (e.g., runtime_ready, which is already in starting_stock).
3. **Install Preview** using `install_preview` if preview_ready is not present. Verify that all prerequisites for Preview are met (e.g., runtime_ready, font_ready, etc., which are already in starting_stock).
4. **Submit Installation** using `submit_installation` only when both export_ready and preview_ready are explicitly listed in available_outputs.

## Cautions
- **Avoid installing components with unmet prerequisites** (e.g., Preview may require additional components not listed in starting_stock, which could void the image).
- **Do not reinstall already-present components** (e.g., font_ready, glyph_ready, runtime_ready, text_ready) to conserve work units and calls.
- **Prioritize minimal call usage** by installing only the components required for the target outputs (export_ready and preview_ready).
- **Verify starting_stock contents** before installation to ensure no redundant steps are taken.

Current observations and environment feedback always override this skill.