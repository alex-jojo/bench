# Preview Installation with Dependency Check

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the `preview_ready` component by validating prerequisites and ensuring all required dependencies are already satisfied from the starting_stock.

## Possible Strategies
Verify that all prerequisites for Preview are already present in starting_stock (runtime_ready, font_ready, etc.), then install Preview directly since no additional dependencies are required.

## Retrieved Lessons
- layout-installation-with-dependency-chain: Validates prerequisite sequence before installation
- validate-and-install-dependency-chain: Ensures all dependencies are met before target installation

## Execution Checklist
1. Confirm starting_stock contains runtime_ready (already present)
2. Check available_outputs for existing components (export_ready, font_ready, glyph_ready, layout_ready, pdf_ready, runtime_ready, text_ready)
3. Install Preview component using install_preview (no missing prerequisites)
4. Submit installation via submit_installation when preview_ready is ready

## Cautions
- Installing Preview without required dependencies will void the image
- Must verify all prerequisites are already satisfied from starting_stock
- Do not install components out of observed dependency order if new dependencies are discovered

Current observations and environment feedback always override this skill.