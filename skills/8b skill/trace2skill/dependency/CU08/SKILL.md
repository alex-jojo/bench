---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Always use 'inspect' to verify prerequisites (e.g., Layout for PDF) are present in available_outputs before installation. Prioritize critical path components (runtime → glyph → font → text → layout → raster → pdf) and avoid non-essential components (Font/Glyph/Screen/Export) once required_output is achieved. Validate all installation prerequisites using available_outputs; for Print, ensure Layout/Raster are present. Submit immediately upon completing required_output to prevent irreversible failures. After each installation, inspect progress to detect missing components early.



## New Section

## Key workflow pattern
1. Read starting_stock and required_output first
2. Install only missing components; some (like glyph_ready) can be installed directly without prerequisites
3. Use inspect to verify readiness before submitting
4. Follow the critical sequence: runtime → glyph → font → text → layout → raster → pdf
5. Validate available_outputs after each installation step
6. Submit only when pdf_ready is available and all requested outputs are fulfilled
## New Section

## Dependency Validation

1. **Check completion**: Confirm target outputs (e.g., text_ready) are in available_outputs before proceeding.
2. **Prerequisite check**: Validate all component dependencies are present in available_outputs before installation.
3. **Avoid redundancy**: Never install components unrelated to the required output.
4. **Critical sequence**: Follow runtime → glyph → font → text → layout → raster → pdf for core workflows.
5. **Reinspect after each step**: Track progress and ensure prerequisites are met before critical components (e.g., PDF requires Layout/Raster).