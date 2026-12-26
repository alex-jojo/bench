# Complete skill directory

## File SKILL.md

---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Verify starting_stock is empty before any installations. Install components in this order: runtime → glyph → font → layout → pdf → export. Submit only when all required outputs are in available_outputs. Check work units before installations. Never install components with missing prerequisites.

**Critical Warning**: Installing without prerequisite verification permanently voids the work image. Always validate dependencies explicitly.

### Workflow Steps
1. Use `inspect` to confirm starting_stock and target outputs
2. Install prerequisite components (runtime, glyph, font) in validated order
3. Install exact required_output components
4. Submit only when all requested outputs are available


## New Section

## Critical workflow patterns
See [references/workflow-patterns.md](references/workflow-patterns.md) for the validated installation order and its operational rationale.
1. **Starting stock check**: Confirm available_outputs is empty before first installation
2. **Installation sequence**: Follow validated order (runtime → glyph → font → layout → pdf → export) to avoid voiding the image
3. **Submission validation**: Ensure all requested outputs are in available_outputs before submitting

## File references/workflow-patterns.md

## Installation Order Reference
The validated trajectory shows this sequence:
1. install_runtime
2. install_glyph
3. install_font
4. install_layout
5. install_pdf
6. install_export
Each step adds a new output without voiding the image. Always verify available_outputs before installing new components.

