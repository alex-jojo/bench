# Install Print for Ready

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component to achieve the required output `print_ready` when all other necessary components are already available.

## Possible Strategies
- Directly install the `print` component since no prerequisites are missing (confirmed via starting_stock)
- Verify `print_ready` is not already available before installation
- Submit immediately after installation completes

## Retrieved Lessons
- From dependency-cu09-cu09-r13: Install `print` directly when no prerequisites are required
- From dependency-cu09-cu09-r07: Follow sequential installation patterns when dependencies exist

## Execution Checklist
1. [inspect] Verify available_outputs do not include `print_ready` (confirmed via starting_stock)
2. [install_print] Install the Print component to produce `print_ready`
3. [submit_installation] Submit the work order when `print_ready` is confirmed

## Cautions
- Do not install redundant components if `print_ready` is already available
- Ensure no missing prerequisites exist before installation
- Submit only when `print_ready` is confirmed in available_outputs
- Avoid installing components that are already ready (e.g., `font_ready`, `glyph_ready`)

Current observations and environment feedback always override this skill.