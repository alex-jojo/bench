# Complete skill directory

## File SKILL.md

---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


## Learning objective

## Workflow Steps
1. Inspect starting_stock to confirm initial state
2. Install components in sequence: runtime, glyph, font, text, layout, pdf, export
3. Validate each installation produces expected output
4. Submit when all required outputs are ready

## New Section

## Installation sequence pattern
Successful workflow: install_runtime → install_glyph → install_font → install_text → install_layout → install_pdf → install_export. This sequence produces runtime_ready, glyph_ready, font_ready, text_ready, layout_ready, pdf_ready, and export_ready without voiding the image. Use this pattern when required_output includes export_ready.
## Critical Workflow Requirements

1. **Verify dependencies first**: Use `inspect` to confirm all prerequisites (e.g., layout_ready, text_ready) exist in `available_outputs` before installing components like PDF.
2. **Prioritize target components**: Install only components directly required for the output (e.g., pdf_ready for Export), avoiding non-essential installs like glyph_ready/raster_ready.
3. **Validate dependency chains**: Systematically check for irreconcilable prerequisite conflicts before installation attempts.
4. **Stop installation immediately**: Submit as soon as the required output is ready to prevent resource waste and prerequisite conflicts.
5. **Track progress iteratively**: After each installation, use `inspect` to monitor `available_outputs` and identify missing prerequisites.

Always verify starting_stock contents before any installation. Follow the installation sequence: runtime → glyph → font → text → layout → pdf → export. Submit only when preview_ready is present in available_outputs. Validate each component's output exists in available_outputs before proceeding.

- [workflow-patterns](references/workflow-patterns.md)


## File references/workflow-patterns.md

## Dependency Validation Pattern
Before installing components:
- Cross-check available_outputs with required outputs
- Ensure prerequisites are met
- Prioritize components needed for final submission

## Submission Trigger
Immediately submit when:
1. All requested outputs are in available_outputs
2. No further installations are needed
3. No prerequisites remain unmet

## Dependency Installation Patterns

### Critical Sequence
Runtime → Glyph → Font installations must occur in this order due to inferred dependencies. Other components may follow based on task requirements.

### Resource Management
Always track work units: Start with 11, reserve 2-3 for submission. Avoid installing components not in required_output.

### Output Progression
[runtime_ready, glyph_ready, font_ready, text_ready] → layout_ready → [pdf_ready, export_ready]. Submit only when all requested outputs are present.

