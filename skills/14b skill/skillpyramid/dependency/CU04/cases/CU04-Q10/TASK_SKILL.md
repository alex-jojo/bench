# Preview Installation Verification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview component when it's missing from the starting_stock and submit when it's ready for use.

## Possible Strategies
Verify if preview_ready is missing from starting_stock, install it directly if no prerequisites are required, and submit when it's confirmed in available_outputs.

## Retrieved Lessons
- **Component Installation Dependency Management**: Confirms the need to validate dependencies before installation, though Preview's dependencies are not explicitly documented.
- **Glyph Installation and Dependency Handling**: Demonstrates that components like Glyph can be installed directly if their base prerequisites (like runtime_ready) are already present.
- **Dependency-Driven Installation Order for Layout**: Highlights the importance of submitting immediately after achieving the required output to avoid unnecessary installations.

## Execution Checklist
1. Use `inspect` to confirm preview_ready is not in starting_stock.
2. Install Preview component via `install_preview` if no prerequisites are missing.
3. Verify preview_ready appears in available_outputs.
4. Submit via `submit_installation` when preview_ready is confirmed.

## Cautions
- Do not install Preview if it's already present in starting_stock.
- Ensure no unmet prerequisites exist for Preview installation (though none are explicitly documented).
- Submit only after preview_ready is confirmed in available_outputs.

Current observations and environment feedback always override this skill.