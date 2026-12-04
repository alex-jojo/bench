---
name: dependency-cu03-cu03-r19
description: |
  Text Component Installation with Prerequisite Validation
---

# Text Component Installation with Prerequisite Validation

## Purpose
Install the Text component while delegating sequential dependency validation to the prerequisite-dependency-management system

## When to Use
When installing the Text component with documented dependencies on Runtime, Glyph, and Font components

## Inputs / Expected Context
- Available outputs from starting_stock
- Episode_completed_operations history
- Required_output specifications
- Remaining work units

## Workflow
1. [reuse skill: prerequisite-dependency-management | when: installing text component with runtime/glyph/font dependencies | provides: sequential prerequisite validation]
2. Confirm `runtime_ready`, `glyph_ready`, and `font_ready` are present in available_outputs through the delegated validation process
3. Execute `install_text` once dependencies are satisfied
4. Submit via `submit_installation` when `text_ready` is confirmed in available_outputs

## Verification
Validate that the prerequisite-dependency-management system successfully enforced the `runtime → glyph → font → text` sequence without image voiding

## Constraints / Guardrails
- The prerequisite-dependency-management system prevents installation of Text without required dependencies
- Do not manually install Text component before dependency validation completes
- Submit only when `text_ready` is explicitly confirmed in available_outputs

## Output
Valid work image with `text_ready` and all prerequisite components properly installed in sequence
