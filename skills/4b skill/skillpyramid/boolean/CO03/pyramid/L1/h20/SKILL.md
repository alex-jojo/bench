---
name: CO-co03-h20
description: |
  Validates file paths in sdk/src/payments/ directory and delegates to payments-module-logic for standardized payment processing
---

# CO-co03-h20: Payments Path Validation

## Purpose
Validates file paths in sdk/src/payments/ directory and delegates to payments-module-logic for standardized payment processing

## When to Use
- Files in sdk/src/payments/... directory
- When payment processing logic needs to be applied
- For paths matching condition a (payments directory) regardless of generated/v2/models

## Inputs / Expected Context
- File paths under sdk/src/payments/
- Payment-related file extensions (ts, py, etc.)
- Directory structure containing payments module components

## Workflow
1. Identify file path starting with sdk/src/payments/
2. Verify directory structure for payments module components
3. [reuse skill: payments-module-logic | when: path starts with sdk/src/payments/ | provides: payments module logic]
4. Apply standardized payment processing logic
5. Delegate to payment-specific handlers when needed

## Verification
- Confirm team assignment is @example/payments for paths matching condition a
- Validate that generated/v2/models overrides are handled correctly
- Check that payment-specific logic is consistently applied through reuse reference

## Constraints / Guardrails
- Only applies to files in sdk/src/payments/ directory
- Overrides are handled through condition priority (a > c/d/e)
- Preserves original file context while applying shared logic
- Does not conflict with quality/core/tooling teams for overriding paths

## Output
Standardized payment module logic implementation with team assignment @example/payments for matching paths
