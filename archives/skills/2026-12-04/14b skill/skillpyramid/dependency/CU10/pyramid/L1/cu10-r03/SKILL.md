---
name: dependency-cu10-cu10-r03
description: |
  Install Font component with verified dependency chain
---

# Font Installation Dependency Chain

## Purpose
Install Font component by delegating prerequisite validation to a shared sequence and executing required dependency steps

## When to Use
When installing Font component to ensure all dependencies (Runtime → Glyph → Font) are properly validated and executed in order

## Inputs / Expected Context
- available_outputs list
- Target component: Font
- Starting_stock state
- Remaining work units

## Workflow
1. [reuse skill: prerequisite-verification-sequence | when: before installation | provides: confirmed prerequisites]
2. Execute install_runtime to ensure Runtime component is available
3. Execute install_glyph to ensure Glyph component is available
4. Execute install_font to achieve font_ready output

## Verification
Confirm font_ready is present in available_outputs after completing the dependency chain without voiding the image

## Constraints / Guardrails
- Must follow exact sequence: Runtime → Glyph → Font
- Cannot skip any step in the dependency chain
- Must verify prerequisites before initiating installation
- Ensure work units are available for each installation step

## Output
font_ready output in available_outputs with verified dependency chain completion
