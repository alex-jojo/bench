---
name: CO-co03-h01
description: |
  Determines the correct team for file paths in sdk/src/payments/... by delegating to payments-module-logic for shared payment module logic
---

# CO-co03-h01: Payments Team Determination

## Purpose
Identifies the correct team for files in sdk/src/payments/... by delegating to the payments-module-logic skill for shared payment processing logic.

## When to Use
- Files in sdk/src/payments/... directory
- When payment module logic needs to be applied
- For paths that satisfy condition a (payments directory) over generated/v2/models

## Inputs / Expected Context
- File paths under sdk/src/payments/
- Payment-related file extensions (ts, py, etc.)
- Directory structure containing payments module components

## Workflow
1. [reuse skill: payments-module-logic | when: path starts with sdk/src/payments/ | provides: payments module logic]
2. Verify directory structure for payments module components
3. Apply standardized payment processing logic
4. Delegate to payment-specific handlers when needed
5. Ensure consistent team assignment for payments module files

## Verification
- Confirm team assignment is @example/payments for paths matching condition a
- Validate that generated/v2/models overrides are handled correctly
- Check that payment-specific logic is consistently applied

## Constraints / Guardrails
- Only applies to files in sdk/src/payments/ directory
- Overrides are handled through condition priority (a > c/d/e)
- Preserves original file context while applying shared logic
- Does not conflict with quality/core/tooling teams for overriding paths

## Output
Standardized payment module logic implementation with team assignment @example/payments for matching paths
