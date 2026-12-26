---
name: dependency-cu07-cu07-r04
description: |
  Install font component with prerequisite validation through sequence management
---

# Font Installation with Sequence Management

## Purpose
Install font_ready component while delegating sequence validation to shared component-installation-sequence-management

## When to Use
When installing font_ready with dependencies on runtime_ready and glyph_ready

## Inputs / Expected Context
- runtime_ready (starting_stock)
- Available_outputs showing glyph_ready status
- Required_output target: font_ready
- Remaining work units

## Workflow
1. [reuse skill: component-installation-sequence-management | when: validating font installation sequence | provides: prerequisite-checked installation flow]
2. Confirm runtime_ready and glyph_ready are present in available_outputs
3. Execute installation through validated sequence management workflow
4. Verify font_ready is achieved without image voiding

## Verification
Confirm font_ready is in available_outputs and no invalid installation attempts occurred

## Constraints / Guardrails
- Must ensure runtime_ready and glyph_ready are present before delegation
- Cannot proceed if sequence management detects unmet dependencies
- Must avoid installing unrelated components like pdf_ready

## Output
Font installation completed with prerequisite validation through shared sequence management
