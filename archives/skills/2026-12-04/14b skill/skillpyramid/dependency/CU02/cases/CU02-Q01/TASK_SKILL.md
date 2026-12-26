# Export and Preview Installation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export and Preview components on a workstation with minimal calls, leveraging existing prerequisites from starting_stock (font, glyph, runtime, text).

## Possible Strategies
1. Verify starting_stock contains required foundational components (font, glyph, runtime, text)
2. Install missing prerequisites for Export (pdf) and Preview (layout) if not already present
3. Install Export and Preview components in sequence
4. Submit when both export_ready and preview_ready are achieved

## Retrieved Lessons
- dependency-cu02-cu02-r14: Confirmed that installing Preview requires verifying prerequisites (layout_ready) first
- dependency-cu02-cu02-r12: Demonstrated that Preview installation depends on completing the foundational sequence (runtime → glyph → font → text → layout)
- dependency-cu02-cu02-r01: Established that Export installation requires pdf_ready as a prerequisite

## Execution Checklist
1. [inspect] Confirm current available_outputs to verify presence of export_ready, preview_ready, layout_ready, and pdf_ready
2. If layout_ready is missing, [install_layout] to satisfy Preview prerequisites
3. If pdf_ready is missing, [install_pdf] to satisfy Export prerequisites
4. [install_export] to produce export_ready
5. [install_preview] to produce preview_ready
6. [submit_installation] when both export_ready and preview_ready are present in available_outputs

## Cautions
- Avoid installing components with missing prerequisites (check via inspect first)
- Do not reinstall components already present in starting_stock (font, glyph, runtime, text)
- Submit only when both required outputs (export_ready and preview_ready) are explicitly ready
- Layout_ready and pdf_ready are critical prerequisites that must be installed before Preview and Export respectively

Current observations and environment feedback always override this skill.