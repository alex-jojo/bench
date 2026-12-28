# Install Preview and Print for Required Outputs

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components to meet the required outputs, leveraging existing ready components and validating prerequisites.

## Possible Strategies
1. Confirm Export is already ready (as per starting_stock).
2. Install Preview and Print components directly, as they do not require additional prerequisites beyond the starting_stock.
3. Submit once both Preview and Print are confirmed as ready.

## Retrieved Lessons
- **dependency-cu03-cu03-r11**: Preview installation sequence requires validating prerequisites (e.g., runtime, glyph, font). Starting_stock includes these, so installation is valid.
- **dependency-cu03-cu03-r14**: Avoid installing non-required components (e.g., Font, Glyph) that could void the work order. Preview and Print are required, so they are installed directly.
- **dependency-cu03-cu03-r04**: Component dependency management ensures prerequisites are validated before installation.

## Execution Checklist
1. **Inspect** the current available_outputs to confirm Export is ready and no missing prerequisites exist for Preview/Print.
2. **Install Preview** using `install_preview` tool. This is valid as layout_ready and other required components are already present.
3. **Install Print** using `install_print` tool. No additional prerequisites are needed beyond the starting_stock.
4. **Submit** the work order via `submit_installation` once both Preview and Print are confirmed as ready.

## Cautions
- **Prerequisite Validation**: Ensure no missing prerequisites exist for Preview/Print. If any are missing, installation will void the work order.
- **Avoid Non-Required Installations**: Do not install Font, Glyph, or other non-required components unless explicitly needed.
- **Submit Only When Ready**: Submit only after confirming all required outputs (Export, Preview, Print) are ready. Invalid actions (e.g., installing without prerequisites) will void the order.

Current observations and environment feedback always override this skill.