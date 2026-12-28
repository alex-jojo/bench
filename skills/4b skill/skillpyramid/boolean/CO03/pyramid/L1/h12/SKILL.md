---
name: CO-co03-h12
description: |
  Determines team ownership based on file path components, with priority to payments module logic
---

# File Path Team Assignment

## Purpose
Assigns team ownership based on file path analysis, prioritizing payments module logic when applicable

## When to Use
- Files in sdk/src/payments/... directory
- Files with 'models' in the directory
- Files with 'generated', 'v2', or other condition-specific patterns

## Inputs / Expected Context
- File path relative to sdk/src/
- Directory structure containing payments module components
- File extensions (ts, py, etc.)
- Presence of 'models', 'generated', or 'v2' directories

## Workflow
1. [reuse skill: payments-module-logic | when: path starts with sdk/src/payments/ | provides: payments module logic]
2. If not, check if path contains 'models' directory (condition e)
   [reuse skill: @example/quality | when: models directory | provides: quality team ownership]
3. If not, apply condition priority rules for generated/v2/etc
4. Assign team based on first matching condition

## Verification
- Confirm team assignment is @example/payments for paths matching condition a
- Validate that payments-module-logic is reused when file is in payments directory
- Check that models condition is applied when not in payments directory
- Ensure condition priority (a > c/d/e) is maintained

## Constraints / Guardrails
- Only applies to files in sdk/src/ directory
- Payments module logic takes precedence over models condition
- Preserves original file context while applying shared logic
- Does not conflict with quality/core/tooling teams for overriding paths

## Output
Team assignment based on file path analysis, with priority to payments module logic
