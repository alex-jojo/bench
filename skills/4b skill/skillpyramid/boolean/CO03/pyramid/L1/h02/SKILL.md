---
name: CO-co03-h02
description: |
  Determines team assignment based on file path components, delegating payments directory files to payments-module-logic for standardized processing
---

# File Path Team Assignment

## Purpose
Assigns files to the correct team based on directory structure, delegating payments directory files to payments-module-logic for standardized processing.

## When to Use
- Files in sdk/src/... directory
- When determining team assignment based on path components
- For files that do not override conditions like generated/v2/models

## Inputs / Expected Context
- File paths under sdk/src/
- Directory structure containing payments module components
- File extensions (ts, py, etc.)

## Workflow
1. Check if any directory component is `v2` → [reuse skill: payments-module-logic | when: v2 directory | provides: payments module logic]
2. If not, verify directory structure for payments module components → [reuse skill: payments-module-logic | when: payments directory | provides: payments module logic]
3. If neither condition is met, default to `@example/core` or `@example/sdk-tooling` based on additional untested factors

## Verification
- Confirm team assignment is @example/payments for paths matching condition a
- Validate that generated/v2/models overrides are handled correctly
- Check that payment-specific logic is consistently applied

## Constraints / Guardrails
- Only applies to files in sdk/src/ directory
- Overrides are handled through condition priority (a > c/d/e)
- Preserves original file context while applying shared logic
- Does not conflict with quality/core/tooling teams for overriding paths

## Output
Team assignment based on path components, with payments directory files delegated to payments-module-logic for standardized processing
